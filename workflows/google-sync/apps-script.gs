/**
 * Mia → Google Sheets sync + Google Drive backup (Apps Script, bound to a Google Sheet).
 *
 * Setup (once):
 *  1. wp-admin → Mia → Settings → tick "Create a new export key" → Save → copy the key.
 *  2. In the Google Sheet: Extensions → Apps Script → paste this file → Save.
 *  3. Project Settings → Script properties → add:
 *       MIA_SITE        https://derival.online
 *       MIA_EXPORT_KEY  <the key>
 *       DRIVE_FOLDER_ID <id of the Drive folder for backups>   (from the folder URL)
 *  4. Run `setup` once (approve the permissions). It runs `nightly` every night between 1 and 2 a.m.
 */

const KEEP_DAYS = 30;

function props_() {
  const p = PropertiesService.getScriptProperties();
  return { site: p.getProperty('MIA_SITE'), key: p.getProperty('MIA_EXPORT_KEY'), folder: p.getProperty('DRIVE_FOLDER_ID') };
}

function fetch_(path) {
  const { site, key } = props_();
  const res = UrlFetchApp.fetch(site.replace(/\/$/, '') + '/wp-json/mia-core/v1/' + path, {
    headers: { 'X-Mia-Export-Key': key },
    muteHttpExceptions: true,
  });
  if (res.getResponseCode() !== 200) throw new Error(path + ' → HTTP ' + res.getResponseCode() + ': ' + res.getContentText().slice(0, 300));
  return res;
}

/** Writes every dataset (students, attempts, answers, reviews, notes) to its own sheet. */
function syncSheets() {
  const data = JSON.parse(fetch_('export').getContentText()).data;
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  Object.keys(data).forEach((name) => {
    const rows = data[name];
    const sheet = ss.getSheetByName(name) || ss.insertSheet(name);
    sheet.clearContents();
    if (!rows.length) { sheet.getRange(1, 1).setValue('(empty)'); return; }
    const head = Object.keys(rows[0]);
    const values = [head].concat(rows.map((r) => head.map((h) => (r[h] === null || r[h] === undefined ? '' : typeof r[h] === 'object' ? JSON.stringify(r[h]) : r[h]))));
    sheet.getRange(1, 1, values.length, head.length).setValues(values);
    sheet.setFrozenRows(1);
  });
  ss.getSheetByName(Object.keys(data)[0]).getRange('A1').setNote('Updated ' + new Date().toISOString());
}

/** Saves a full database dump (db.sql.gz) to Drive and deletes backups older than KEEP_DAYS. */
function backupToDrive() {
  const { folder } = props_();
  const dir = DriveApp.getFolderById(folder);
  const blob = fetch_('backup').getBlob().setName('derival-' + Utilities.formatDate(new Date(), 'Asia/Ho_Chi_Minh', 'yyyyMMdd-HHmm') + '.sql.gz');
  dir.createFile(blob);
  const limit = Date.now() - KEEP_DAYS * 864e5;
  const files = dir.getFiles();
  while (files.hasNext()) {
    const f = files.next();
    if (/^derival-.*\.sql\.gz$/.test(f.getName()) && f.getDateCreated().getTime() < limit) f.setTrashed(true);
  }
}

function nightly() {
  syncSheets();
  backupToDrive();
}

function setup() {
  ScriptApp.getProjectTriggers().forEach((t) => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('nightly').timeBased().everyDays(1).atHour(1).create();
  nightly();
}
