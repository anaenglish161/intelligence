/* YouPass Dictation / Shadowing collector (adapter youpass-drills, D-50).
 *
 * Run in a browser tab that is logged in to YouPass (Claude: javascript_tool on that tab). The tab only reads
 * what the page itself already loads (lesson JSON, content pack, audio manifest) and posts it to the Mia raw sink
 * with a short-lived upload ticket (MCP tool mia_raw_ticket: valid 2 hours, paths under youpass-drills/ only).
 * No YouPass credentials and no Mia API key ever enter the page. Then run MCP mia_import_drills (or drills.py).
 *
 *   MiaCollect.setup('https://derival.online', '<ticket>')
 *   dictation.youpass.vn  → await MiaCollect.dictation()             every lesson (≈160), ~2 per second; YouPass allows
 *                           30 lessons per hour per account (HTTP 429 quota): the run stops and returns `left`.
 *                           await MiaCollect.dictation(['c17t1-p2b']) only these
 *   shadowing.youpass.vn  → await MiaCollect.shadowing()             content pack + audio manifest
 */
( function () {
	'use strict';
	const DELAY = 500; // be polite to YouPass
	let SITE = '', TICKET = '';
	const sleep = ( ms ) => new Promise( ( r ) => setTimeout( r, ms ) );
	const send = async ( rel, body ) => {
		if ( ! SITE || ! TICKET ) throw new Error( 'call MiaCollect.setup(site, ticket) first' );
		const r = await fetch( SITE.replace( /\/$/, '' ) + '/wp-json/mia-core/v1/raw?path=' + encodeURIComponent( 'youpass-drills/' + rel ), {
			method: 'POST',
			headers: { 'Content-Type': 'application/json', 'X-Mia-Raw-Token': TICKET },
			body: JSON.stringify( body ),
		} );
		if ( ! r.ok ) throw new Error( 'sink ' + r.status );
		return r.json();
	};
	async function lessonIds() {
		const src = [ ...document.querySelectorAll( 'script[src], link[href]' ) ].map( ( e ) => e.src || e.href ).find( ( u ) => /\/assets\/data-[\w-]+\.js$/.test( u ) )
			|| ( await ( await fetch( '/' ) ).text() ).match( /\/assets\/data-[\w-]+\.js/ )?.[ 0 ];
		const t = await ( await fetch( src ) ).text();
		return [ ...new Set( [ ...t.matchAll( /id:"(c\d+t\d+-p\d[a-z]?)"/g ) ].map( ( m ) => m[ 1 ] ) ) ];
	}
	window.MiaCollect = {
		setup( site, ticket ) { SITE = String( site ); TICKET = String( ticket ); return 'ok'; },
		lessonIds,
		async dictation( only ) {
			if ( location.host !== 'dictation.youpass.vn' ) throw new Error( 'open dictation.youpass.vn first' );
			const ids = only && only.length ? only : await lessonIds();
			let ok = 0;
			const failed = [];
			for ( const id of ids ) {
				try {
					const r = await fetch( '/api/lesson?id=' + encodeURIComponent( id ), { credentials: 'include' } );
					if ( 429 === r.status ) { // YouPass quota: 30 lessons per hour per account. Stop, do not push on.
						const q = await r.json().catch( () => ( {} ) );
						return { total: ids.length, ok, failed, stopped: 'quota', retry_after_sec: q.retryAfterSec || 3600, left: ids.slice( ids.indexOf( id ) ) };
					}
					if ( ! r.ok ) throw new Error( 'http ' + r.status );
					const j = await r.json();
					j.collected_at = Date.now();
					j.origin = location.origin;
					await send( 'dictation/' + id + '.json', j );
					ok++;
				} catch ( e ) {
					failed.push( id + ': ' + e.message );
				}
				await sleep( DELAY );
			}
			return { total: ids.length, ok, failed };
		},
		async shadowing() {
			if ( location.host !== 'shadowing.youpass.vn' || ! window.Content ) throw new Error( 'open shadowing.youpass.vn first' );
			const ver = ( document.querySelector( 'script[src*="content.js"]' )?.src.match( /v=([\w-]+)/ ) || [] )[ 1 ] || '';
			const full = await ( await fetch( '/audio/manifest.json' + ( ver ? '?v=' + ver : '' ) ) ).json();
			const manifest = {}; // file, duration and word timings only (the prosody data is not used by Mia)
			Object.entries( full ).forEach( ( [ id, voices ] ) => {
				manifest[ id ] = {};
				Object.entries( voices ).forEach( ( [ v, x ] ) => { manifest[ id ][ v ] = { file: x.file, dur: x.dur, words: x.words }; } );
			} );
			const C = window.Content;
			const res = await send( 'shadowing.json', { content: { schemaVersion: C.schemaVersion, TOPICS: C.TOPICS }, manifest, version: ver, origin: location.origin, collected_at: Date.now() } );
			return { topics: ( C.TOPICS || [] ).length, saved: res };
		},
	};
	return 'MiaCollect ready';
}() );
