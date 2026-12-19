/* Grading calibration — runs in Claude desktop's browser pane, in a tab on https://e-learning.youpass.vn where the
 * project owner is logged in. Paste the whole file with javascript_tool, then call window.YPC.* (see README.md).
 * Uses the owner's own YouPass session (cookie auth_token) only for the owner's own account; never sends it elsewhere.
 * Endpoints found 2026-12-19 (reverse-engineering/youpass): submit = lorvaix.youpass.vn/v1/quizzes/<id>/submit,
 * audio upload = api.youpass.vn/v2/files/upload, transcript = lorvaix …/speaking/recording, result = api …/v1/answers/<id>.
 */
( () => {
	const cookie = ( n ) => decodeURIComponent( ( document.cookie.split( ';' ).map( ( c ) => c.trim() ).find( ( c ) => c.startsWith( n + '=' ) ) || '=' ).split( '=' ).slice( 1 ).join( '=' ) );
	const sleep = ( ms ) => new Promise( ( r ) => setTimeout( r, ms ) );
	const MIA = 'https://derival.online/wp-json';
	const FOLDER = '52e5eb68-9da3-4ce6-8142-cc4a1e97180f'; // folderAnswerSpeaking.practiceDraft in the YouPass bundle
	const S = { tok: '', dev: '', miaKey: '', q: {}, results: {}, map: {} };

	const yp = async ( url, opt = {} ) => {
		const r = await fetch( url, { ...opt, headers: { Authorization: 'Bearer ' + S.tok, 'X-Device-Id': S.dev, ...( opt.headers || {} ) } } );
		const j = await r.json().catch( () => null );
		return { status: r.status, j };
	};
	const question = async ( quiz ) => {
		if ( ! S.q[ quiz ] ) S.q[ quiz ] = ( await yp( 'https://api.youpass.vn/v1/quizzes/' + quiz ) ).j.data.questions[ 0 ].id;
		return S.q[ quiz ];
	};
	const quota = async ( quiz ) => {
		const { j } = await yp( 'https://api-loyalty.youpass.vn/internal/v1/subscriptions/quotas?action_type=writing_ai_turn&action_ref_id=' + quiz );
		const s = ( j && j.data && j.data.subscriptions_quota ) || [];
		return s.reduce( ( n, x ) => n + ( x.total_quota - x.used_quota ), 0 );
	};
	const post = ( url, body ) => yp( url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify( body ) } );

	async function init( { miaKey } ) {
		S.tok = cookie( 'auth_token' );
		S.dev = cookie( 'device_id' );
		S.miaKey = miaKey;
		const me = await yp( 'https://api.youpass.vn/v1/users/me' );
		if ( me.status !== 200 ) throw new Error( 'Not logged in to YouPass' );
		return { ok: true, pro: !! me.j.data.user_subscription, expires: me.j.data.user_subscription && me.j.data.user_subscription.expires_at };
	}

	/** jobs: [{mia, quiz, text}] → {mia: answerId | 'error …'} */
	async function submitWriting( jobs ) {
		const out = {};
		for ( const x of jobs ) {
			if ( ( await quota( x.quiz ) ) < 1 ) { out[ x.mia ] = 'no quota'; continue; }
			const { j } = await post( `https://lorvaix.youpass.vn/v1/quizzes/${ x.quiz }/submit`, { submission_type: 'CHARGED', mode: 'free_style', answer: { writing: [ { answer: x.text, id: await question( x.quiz ) } ], type: 7, status: 'completed', completed_duration: 1200, summary: { left_time: '00:00' } } } );
			out[ x.mia ] = ( j && j.data && j.data.id ) || 'error ' + JSON.stringify( j ).slice( 0, 160 );
			S.map[ x.mia ] = { yp: out[ x.mia ], skill: 'writing' };
			await sleep( 1500 );
		}
		return out;
	}

	const miaFile = async ( rel ) => {
		const r = await fetch( `${ MIA }/mia-data/v1/files/content?encoding=base64&path=` + encodeURIComponent( 'uploads/mia-private/' + rel ), { headers: { Authorization: 'Bearer ' + S.miaKey } } );
		const j = await r.json();
		const bin = atob( j.content );
		const u = new Uint8Array( bin.length );
		for ( let i = 0; i < bin.length; i++ ) u[ i ] = bin.charCodeAt( i );
		return u;
	};

	/** jobs: [{mia, quiz, audio}] (audio = rec/… path under mia-private) → {mia: answerId | 'too short' | 'error …'} */
	async function submitSpeaking( jobs ) {
		const out = {};
		for ( const x of jobs ) {
			try {
				if ( ( await quota( x.quiz ) ) < 1 ) { out[ x.mia ] = 'no quota'; continue; }
				const bytes = await miaFile( x.audio );
				const ext = x.audio.split( '.' ).pop();
				const fd = new FormData();
				fd.append( 'folder', FOLDER );
				fd.append( 'file', new Blob( [ bytes ], { type: ext === 'wav' ? 'audio/wav' : 'audio/webm' } ), 'recording.' + ext );
				const up = await yp( 'https://api.youpass.vn/v2/files/upload', { method: 'POST', body: fd } );
				const fid = up.j && up.j.data && up.j.data.id;
				const tr = ( await post( `https://lorvaix.youpass.vn/v1/quizzes/${ x.quiz }/speaking/recording`, { file_id: fid } ) ).j;
				const d = ( tr && tr.data ) || {};
				if ( ! d.transcript ) { out[ x.mia ] = 'no transcript'; continue; }
				const sb = ( await post( `https://lorvaix.youpass.vn/v1/quizzes/${ x.quiz }/submit`, { type: 8, question_id: await question( x.quiz ), file_id: fid, transcript: d.transcript, submission_type: 'CHARGED', raw: d.raw } ) ).j;
				if ( sb && sb.error_code === 'skipped_too_short' ) { out[ x.mia ] = 'too short'; continue; }
				const s = ( sb && sb.data ) || {};
				out[ x.mia ] = s.answer_id || s.id || 'error ' + JSON.stringify( sb ).slice( 0, 160 );
				if ( typeof out[ x.mia ] === 'number' ) S.map[ x.mia ] = { yp: out[ x.mia ], skill: 'speaking' };
			} catch ( e ) { out[ x.mia ] = 'error ' + e.message; }
			await sleep( 1500 );
		}
		return out;
	}

	const W = { TR: 'tr', CC: 'cc', LR: 'lr', GR: 'gr' };
	function normalize( a, skill ) {
		const rd = a.review_detail || {};
		if ( skill === 'writing' ) {
			const scores = {};
			for ( const [ C, c ] of Object.entries( W ) ) {
				const d = rd[ c + '_detail' ] || {};
				scores[ C ] = { band: rd[ c + '_score' ], source: d.source, council: d.council_bands, descriptor_quote: d.descriptor_quote || '', justification: d.justification || '' };
			}
			const hl = ( ( rd.highlights || {} ).spans || [] ).map( ( h ) => ( { criterion: h.criterion === 'TA' ? 'TR' : h.criterion, quote: h.quote, fix: h.fix, why: h.why, error_type: h.error_type || '' } ) );
			return { band: rd.overall_band_score ?? a.band_score, scores, highlights: hl };
		}
		const b = a.band_score_detail || {};
		const just = ( c ) => ( ( rd[ c + '_detail' ] || {} ).justification ) || undefined;
		const scores = { FC: { band: b.FC }, PR: { band: b.PR }, LR: { band: b.LR, justification: just( 'lr' ) }, GR: { band: b.GRA, justification: just( 'gr' ) } };
		const raw = Array.isArray( rd.highlights ) ? rd.highlights : ( ( rd.highlights || {} ).spans || [] );
		const hl = raw.filter( ( h ) => h.criterion && h.criterion !== 'PR' ).map( ( h ) => ( { criterion: h.criterion === 'GRA' ? 'GR' : h.criterion, quote: h.quote, fix: h.fix || '', why: h.why || '', error_type: h.error_type || '' } ) );
		return { band: b.overall ?? a.band_score, scores, highlights: hl };
	}

	/** Wait until every submitted answer is graded; returns the compact scores (full results stay in YPC.results). */
	async function collect( map = S.map, { timeoutMs = 20 * 60 * 1000 } = {} ) {
		const t0 = Date.now();
		const left = new Set( Object.keys( map ) );
		while ( left.size && Date.now() - t0 < timeoutMs ) {
			for ( const m of [ ...left ] ) {
				const { j } = await yp( 'https://api.youpass.vn/v1/answers/' + map[ m ].yp );
				const a = j && j.data;
				if ( ! a ) continue;
				const done = map[ m ].skill === 'writing' ? ( a.review_detail || {} ).marking_stage === 'COMPLETED' : !! ( a.band_score_detail && a.band_score_detail.overall != null );
				if ( done ) { S.results[ m ] = { yp: map[ m ].yp, skill: map[ m ].skill, ...normalize( a, map[ m ].skill ) }; left.delete( m ); }
			}
			if ( left.size ) await sleep( 20000 );
		}
		const compact = {};
		for ( const [ m, r ] of Object.entries( S.results ) ) compact[ m ] = { yp: r.yp, skill: r.skill, band: r.band, scores: Object.fromEntries( Object.entries( r.scores ).map( ( [ k, v ] ) => [ k, [ v.band, v.source || '' ] ] ) ), errors: r.highlights.length };
		return { pending: [ ...left ], results: compact };
	}

	/** Write the YouPass result over the Mia result (reviewed by a teacher). Only after the owner approved these ids. */
	async function overwrite( ids ) {
		const out = {};
		for ( const m of ids ) {
			const r = S.results[ m ];
			if ( ! r ) { out[ m ] = 'no YouPass result'; continue; }
			const res = await fetch( `${ MIA }/mia-core/v1/attempts/${ m }/external-review`, { method: 'POST', headers: { Authorization: 'Bearer ' + S.miaKey, 'Content-Type': 'application/json' }, body: JSON.stringify( { source: 'youpass', ref: String( r.yp ), band: r.band, scores: r.scores, highlights: r.highlights } ) } );
			out[ m ] = res.status;
		}
		return out;
	}

	async function restore( ids ) {
		const out = {};
		for ( const m of ids ) {
			const res = await fetch( `${ MIA }/mia-core/v1/attempts/${ m }/external-review`, { method: 'POST', headers: { Authorization: 'Bearer ' + S.miaKey, 'Content-Type': 'application/json' }, body: '{"restore":true}' } );
			out[ m ] = res.status;
		}
		return out;
	}

	window.YPC = { init, quota, submitWriting, submitSpeaking, collect, overwrite, restore, results: S.results, map: S.map };
} )();
