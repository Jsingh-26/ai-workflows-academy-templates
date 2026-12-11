// Way 4: pick up the newest CSV export from a Drive folder.
// Put it on a timer: Triggers > Add trigger > Time-driven > Day timer.
const DRIVE = {
  folderName: 'Quillmoor exports',
  tab: 'From Drive',
};

function importNewestCsv() {
  const folder = DriveApp.getFoldersByName(DRIVE.folderName).next();
  const files = folder.getFilesByType(MimeType.CSV);
  let newest = null;
  while (files.hasNext()) {
    const f = files.next();
    if (!newest || f.getLastUpdated() > newest.getLastUpdated()) newest = f;
  }
  if (!newest) return;
  const rows = Utilities.parseCsv(newest.getBlob().getDataAsString());
  const ss = SpreadsheetApp.getActive();
  const sheet = ss.getSheetByName(DRIVE.tab) || ss.insertSheet(DRIVE.tab);
  sheet.clearContents();
  sheet.getRange(1, 1, rows.length, rows[0].length).setValues(rows);
}
