#!/usr/bin/env bash
# mia.sh - thin curl wrapper for the Mia Data API (derival.online).
#
# Key: $MIA_API_KEY if set, else the repo's secrets/mia.env (owner decision 2026-12-19: the key lives in the repo).
#
# Env: MIA_URL (default https://derival.online/wp-json/mia-data/v1)
# Needs: curl, jq, base64.
set -euo pipefail

MIA_URL="${MIA_URL:-https://derival.online/wp-json/mia-data/v1}"
WP_URL="${MIA_URL%/mia-data/v1}"

usage() {
	cat <<'EOF'
Usage: mia.sh <command> [args]

  status                              Site, versions, table prefix, settings
  sql "<SQL>" [max_rows]              Run one statement (sent base64-encoded)
  sqlf <file.sql> [--tx]              Run a file of statements, one per line (optionally in a transaction)
  tables                              List tables
  table <name> [limit]                Columns, indexes, DDL, sample rows
  export [table ...]                  Dump tables (all if none) into a backup
  ls [path] [--recursive]             List files under wp-content
  cat <path>                          Print a text file
  get <path> <local-file>             Download any file (binary safe)
  put <local-file> <path>             Write a file (overwrite, auto backup)
  upload <local-file> <dir> [--media] Multipart upload; --media registers it in the Media Library
  rm <path> [--recursive]             Delete (auto backup)
  mv <from> <to>  |  cp <from> <to>   Move / copy
  mkdir <path>
  option <name>                       Read an option
  backups                             List backups
  restore <id>                        Restore a backup (current state is backed up first)
  download <id> <file> [local]        Download a file from a backup (e.g. db.sql.gz)
  log [limit]                         Audit log
  raw <METHOD> <route> [json]         Any mia-data route, e.g. raw PUT /options/blogname '{"value":"Mia"}'
  wp <METHOD> <route> [json]          Core WP REST, e.g. wp GET '/wp/v2/posts?per_page=5'
EOF
}

if [[ -z "${MIA_API_KEY:-}" ]]; then
	_env="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)/secrets/mia.env"
	[[ -f "$_env" ]] && MIA_API_KEY="$(sed -n 's/^MIA_API_KEY=//p' "$_env" | tr -d '\r')"
fi
auth=()
if [[ -n "${MIA_API_KEY:-}" ]]; then auth=(-H "X-Mia-Api-Key: ${MIA_API_KEY}"); fi

# req METHOD URL [json-body]  -> prints body; exits 1 on HTTP >= 400
req() {
	local method="$1" url="$2" body="${3:-}" out code
	out="$(mktemp)"
	local args=(-sS -X "$method" -o "$out" -w '%{http_code}' -H 'Accept: application/json' "${auth[@]}")
	if [[ -n "$body" ]]; then args+=(-H 'Content-Type: application/json' --data-binary @-); fi
	code="$(printf '%s' "$body" | curl "${args[@]}" "$url")"
	if jq . "$out" 2>/dev/null; then :; else cat "$out"; echo; fi
	rm -f "$out"
	if (( code >= 400 )); then echo "HTTP $code" >&2; return 1; fi
}
api() { req "$1" "${MIA_URL}$2" "${3:-}"; }
b64() { base64 -w0 2>/dev/null || base64 | tr -d '\n'; }
qs() { jq -rn --arg v "$1" '$v|@uri'; }

cmd="${1:-}"; shift || true
case "$cmd" in
	status)  api GET /status ;;
	sql)
		[[ $# -ge 1 ]] || { usage; exit 2; }
		api POST /sql "$(jq -n --arg q "$(printf '%s' "$1" | b64)" --argjson m "${2:-1000}" '{query_b64:$q, max_rows:$m}')" ;;
	sqlf)
		[[ -f "${1:-}" ]] || { echo "file not found" >&2; exit 2; }
		tx=false; [[ "${2:-}" == "--tx" ]] && tx=true
		api POST /sql "$(grep -v '^\s*\(--.*\)\?$' "$1" | jq -R . | jq -s --argjson tx "$tx" '{queries:., transaction:$tx}')" ;;
	tables)  api GET /db/tables ;;
	table)   api GET "/db/tables/$1?limit=${2:-20}" ;;
	export)  api POST /db/export "$(jq -n '$ARGS.positional as $t | if ($t|length)>0 then {tables:$t} else {} end' --args "$@")" ;;
	ls)
		rec=0; [[ "${2:-}" == "--recursive" || "${1:-}" == "--recursive" ]] && rec=1
		path="${1:-}"; [[ "$path" == "--recursive" ]] && path=""
		api GET "/files?path=$(qs "$path")&recursive=$rec" ;;
	cat)     curl -fsS "${auth[@]}" "${MIA_URL}/files/content?raw=1&path=$(qs "$1")" ;;
	get)     curl -fsS "${auth[@]}" -o "$2" "${MIA_URL}/files/content?raw=1&path=$(qs "$1")" && echo "saved $2" ;;
	put)
		[[ -f "${1:-}" ]] || { echo "local file not found" >&2; exit 2; }
		api PUT /files/content "$(jq -n --arg p "$2" --rawfile c <(b64 < "$1") '{path:$p, content_b64:$c}')" ;;
	upload)
		[[ -f "${1:-}" ]] || { echo "local file not found" >&2; exit 2; }
		media=0; [[ "${3:-}" == "--media" ]] && media=1
		curl -sS "${auth[@]}" -F "file=@$1" --form-string "dir=${2:-uploads}" --form-string "register_media=$media" \
			"${MIA_URL}/files/upload" | jq . ;;
	rm)
		rec=false; [[ "${2:-}" == "--recursive" ]] && rec=true
		api DELETE "/files?path=$(qs "$1")&recursive=$rec" ;;
	mv)      api POST /files/move "$(jq -n --arg f "$1" --arg t "$2" '{from:$f, to:$t}')" ;;
	cp)      api POST /files/copy "$(jq -n --arg f "$1" --arg t "$2" '{from:$f, to:$t}')" ;;
	mkdir)   api POST /files/mkdir "$(jq -n --arg p "$1" '{path:$p}')" ;;
	option)  api GET "/options/$(qs "$1")" ;;
	backups) api GET /backups ;;
	restore) api POST "/backups/$1/restore" ;;
	download)
		dest="${3:-$(basename "$2")}"
		curl -fsS "${auth[@]}" -o "$dest" "${MIA_URL}/backups/$1/download?file=$(qs "$2")" && echo "saved $dest" ;;
	log)     api GET "/log?limit=${1:-50}" ;;
	raw)     api "$1" "$2" "${3:-}" ;;
	wp)      req "$1" "${WP_URL}$2" "${3:-}" ;;
	""|-h|--help|help) usage ;;
	*) echo "unknown command: $cmd" >&2; usage; exit 2 ;;
esac
