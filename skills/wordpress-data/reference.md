# Mia Data API: reference

Base: `https://derival.online/wp-json/mia-data/v1`. Every request needs `X-Mia-Api-Key`.
Bodies are JSON (`Content-Type: application/json`) except `/files/upload` (multipart).
Booleans accept `true/false/1/0`. Errors look like `{"code": "...", "message": "...", "data": {"status": N}}`.

The same key also authenticates WordPress core endpoints (`/wp-json/wp/v2/...`) as the key's admin user.

## Authentication and switch

| Status / code | Meaning |
|---|---|
| `403 mia_api_disabled` | API switched off in wp-admin → Tools → Mia Data API |
| `401 mia_invalid_key` | Unknown or revoked key |
| `403 mia_key_owner_invalid` | The key's owner no longer exists or is no longer an administrator |
| `401/403 mia_forbidden` | No key sent (or user without `manage_options`) |

Keys are created in wp-admin (shown once), stored only as SHA-256 hashes, and can be revoked there.

## Status

`GET /status` → `site` (name, home, rest_root), `versions` (wordpress, php, mysql, mia_core),
`database` (name, prefix, tables), `paths` (wp_content, uploads, uploads_url), `limits` (upload_max_filesize,
post_max_size, memory_limit, max_execution_time), `theme`, `plugins` (active), `settings`, `auth` (`via`, `key` {id, label}, `user_id`).

## SQL

`POST /sql`

| Param | Default | |
|---|---|---|
| `query` | | One statement (any: SELECT, UPDATE, ALTER, DROP...) |
| `query_b64` | | Same, base64-encoded (use when a WAF blocks raw SQL) |
| `queries` | | Array of statements, run in order (stops at the first error) |
| `params` | | Values for `%s` `%d` `%f` placeholders (via `$wpdb->prepare`; single `query` only) |
| `max_rows` | 1000 | Rows returned per SELECT (`0` = unlimited) |
| `backup` | true | Snapshot the affected tables before UPDATE/DELETE/REPLACE/ALTER/DROP/TRUNCATE/RENAME |
| `transaction` | false | Wrap `queries` in START TRANSACTION / COMMIT, roll back on error |

Response:
```json
{
  "results": [
    {"index": 0, "type": "read", "ok": true, "row_count": 1, "columns": ["ID"], "rows": [{"ID": "1"}], "truncated": false, "ms": 1},
    {"index": 1, "type": "write", "ok": true, "rows_affected": 3, "insert_id": 0, "ms": 2}
  ],
  "backup": {"id": "20261203-101500-ab12cd", "warnings": []},
  "transaction": null
}
```
A failed statement has `"ok": false, "error": "..."` and the HTTP status becomes 400.
Values come back as strings (as from `$wpdb`). Use the prefix from `/status` (`wp_` is not guaranteed).

## Database

| Route | |
|---|---|
| `GET /db/tables` | `prefix`, `tables: [{name, engine, rows, data_bytes, index_bytes, collation, updated}]` |
| `GET /db/tables/{table}?limit=20&offset=0` | `columns` (SHOW FULL COLUMNS), `indexes`, `create` (DDL), `total`, `rows` sample |
| `POST /db/export` `{tables?: [...]}` | Dump (all tables if omitted) into a backup; returns `backup` and `download` URL |

## Files (relative to `wp-content/`)

Paths may start with or without `wp-content/`. `..`, NUL and symlinks leading outside are rejected.
The backup folder `uploads/mia-backups-*` is read-only here (use `/backups`).

| Route | Params | Notes |
|---|---|---|
| `GET /files` | `path` (`''` = wp-content), `recursive`, `limit` (2000, max 20000) | `entries: [{path, type, size, modified, mime, url}]`, `truncated` |
| `GET /files/content` | `path`, `encoding` = auto\|text\|base64, `raw` | auto: UTF-8 text inline, otherwise base64. Max 25 MB inline (`413 mia_too_large`); `raw=1` streams the file bytes with its MIME type |
| `PUT /files/content` | `path`, `content` or `content_b64`, `overwrite` (true), `backup` (true) | Creates parent folders. 201 if new, 200 if overwritten (backup taken) |
| `POST /files/upload` | multipart `file`, `dir`, `filename`, `overwrite` (false), `register_media` (false), `backup` | `register_media` creates an attachment and thumbnails (file must be under uploads/). Returns `file`, `attachment_id` |
| `POST /files/move` | `from`, `to`, `overwrite` (false), `backup` | Files or folders |
| `POST /files/copy` | `from`, `to`, `overwrite` (false) | Files or folders (recursive) |
| `POST /files/mkdir` | `path` | Recursive, 201 |
| `DELETE /files` | `path`, `recursive` (false), `backup` (true) | A non-empty folder needs `recursive=true` (else `409 mia_dir_not_empty`). wp-content itself can't be deleted |

Errors: `mia_bad_path` (400/404), `mia_exists` (409), `mia_backup_protected` (403), `mia_bad_base64`,
`mia_write_failed` / `mia_delete_failed` (500, usually file permissions).

Uploading through PHP is limited by `upload_max_filesize` / `post_max_size` (see `/status`).
For very big files, upload in chunks with `PUT /files/content` is **not** supported (it overwrites);
ask the owner to use hPanel File Manager instead.

## Options

| Route | Params |
|---|---|
| `GET /options` | `search` (LIKE on name), `limit` (200), `offset` → `options: [{name, autoload, bytes}]`, `total` |
| `GET /options/{name}` | `raw=1` also returns the stored (serialized) string → `{name, value, autoload, raw}` |
| `PUT /options/{name}` | `value` (any JSON), `autoload` (optional bool), `backup` |
| `DELETE /options/{name}` | `backup` |

`value` is stored with `update_option`, so arrays/objects are serialized by WordPress.

## Meta

`/meta/{type}/{id}`, where type is `post`, `user`, `term` or `comment` (`400 mia_bad_meta_type` otherwise).

| Method | Params |
|---|---|
| GET | `key` (optional) → `{type, id, meta}`; `meta` is `{key: [values]}`, or the list of values when `key` is given |
| PUT/POST | `key`, `value`, `prev_value` (only update rows with this value), `add` (true = add another row instead of updating) |
| DELETE | `key`, `value` (optional: delete only rows with this value) |

Writes and deletes back up the object's existing meta rows first.

## Backups

Stored in `wp-content/uploads/mia-backups-<random>/<id>/` (blocked from the web), kept `retention_days` (7).
Id format: `YYYYMMDD-HHMMSS-xxxxxx` (UTC).

| Route | |
|---|---|
| `GET /backups` | `retention_days`, `backups: [{id, created_at, reason, key_id, user_id, tables, files, options, meta, warnings}]` (newest first) |
| `GET /backups/{id}` | One manifest |
| `POST /backups/{id}/restore` | Restores tables (drop + recreate + data), files, options, meta → `{restored: {tables, files, options, meta}, pre_restore_backup, errors}`. The current state is snapshotted first (`pre_restore_backup`), so a restore can itself be undone. 207 if some items failed |
| `GET /backups/{id}/download?file=db.sql.gz` | Streams a file from the backup (`manifest.json`, `db.sql.gz`, `files/<path>`, `options.json`, `meta.json`) |
| `DELETE /backups/{id}` | Delete now |

`db.sql.gz` is a plain MySQL dump (one statement per line), usable with `gunzip -c db.sql.gz | mysql`.

## Audit log

`GET /log?limit=100&offset=0` → `entries: [{id, created_at, key_id, user_id, ip, method, route, action, summary, status, backup_id}]`.
Logged: every mia-data request (except reading `/log`), every non-GET core request made with a key, and
admin-page actions. Kept `log_retention_days` (90).

## Core WordPress endpoints with the key

Use these for content when possible. They handle slugs, caches, revisions and hooks.

```
GET    /wp-json/wp/v2/posts?per_page=100&status=any&context=edit
POST   /wp-json/wp/v2/posts           {"title":"...","content":"...","status":"draft"}
POST   /wp-json/wp/v2/posts/123       {"content":"..."}
DELETE /wp-json/wp/v2/posts/123?force=true
GET    /wp-json/wp/v2/pages | users | categories | tags | media
POST   /wp-json/wp/v2/media           (binary body + Content-Disposition: attachment; filename=a.jpg)
DELETE /wp-json/wp/v2/media/45?force=true
```
These core calls are **not** auto-backed up. Before a destructive core call, export what you change, e.g.
`POST /db/export {"tables":["wp_posts","wp_postmeta"]}`.

## Settings (wp-admin only)

`enabled` (false), `retention_days` (7), `backup_max_table_mb` (200), `backup_max_files_mb` (500),
`log_retention_days` (90). Stored in option `mia_data_api_settings`.
