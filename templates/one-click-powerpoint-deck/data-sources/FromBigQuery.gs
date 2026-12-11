// Way 3: run a BigQuery query and write the result into the sheet.
// Needs the BigQuery service (Services > BigQuery API) and a Google Cloud project.
const BQ = {
  projectId: 'your-cloud-project-id',
  query: 'SELECT week, region, revenue, orders, returns, target ' +
         'FROM `your-cloud-project-id.sales.weekly` ORDER BY week, region',
  tab: 'From BigQuery',
};

function refreshFromBigQuery() {
  const result = BigQuery.Jobs.query({ query: BQ.query, useLegacySql: false }, BQ.projectId);
  const header = result.schema.fields.map(f => f.name);
  const rows = (result.rows || []).map(r => r.f.map(c => c.v));
  const ss = SpreadsheetApp.getActive();
  const sheet = ss.getSheetByName(BQ.tab) || ss.insertSheet(BQ.tab);
  sheet.clearContents();
  sheet.getRange(1, 1, rows.length + 1, header.length).setValues([header, ...rows]);
}
