# One Click PowerPoint Deck

Free template from the AI Workflows Academy video **One Click PowerPoint Deck**.
One click in a Google Sheet builds an editable PowerPoint deck: real, editable charts, a scorecard,
an action list and a region deep dive. Claude writes the script once. After that no AI runs and it costs nothing.

**Fastest way:** make your own copy of the template Sheet (the script comes with it):
https://aiworkflowsacademy.vercel.app/deck

## What is in this folder

| File | What it is |
| --- | --- |
| `Code.gs` | Apps Script file 1: adds the **Reports** menu and reads the Sales and Actions tabs |
| `DeckBuilder.html` | Apps Script file 2: builds the deck in your browser with [PptxGenJS](https://github.com/gitbrent/PptxGenJS) (MIT) |
| `prompts.md` | Every prompt from the video |
| `Quillmoor_weekly_sales_SAMPLE.xlsx` | Sample data for the Sales tab |
| `Actions_SAMPLE.csv` | Sample data for the Actions tab |
| `data-sources/FromBigQuery.gs` | Optional: pull data in from a BigQuery query |
| `data-sources/FromDrive.gs` | Optional: pick up the newest CSV from a Drive folder, on a timer |

Quillmoor Outfitters is a made-up company. All data is made up.

## Set it up yourself (about 15 minutes, once)

1. In Google Sheets, import `Quillmoor_weekly_sales_SAMPLE.xlsx` (File > Import > Upload), or use your own sheet.
   The data must be on a tab named **Sales**, headers in row 1, columns in this order:
   Week (a date), Region, Revenue, Orders, Returns, Target.
2. Optional: add a tab named **Actions** with the columns Action, Owner, Due, Status (see `Actions_SAMPLE.csv`).
3. Extensions > Apps Script. Replace what is in `Code.gs` with `Code.gs` from this folder.
4. Click **+ > HTML**, name it `DeckBuilder`, and paste in `DeckBuilder.html`.
5. Save, go back to the sheet and reload it once. A **Reports** menu appears.
6. Reports > **Build Monday deck**. The first time, Google asks you to authorize your own script.
   On a personal account you may see "Google hasn't verified this app": click Advanced, then continue.
   The script only works with this one spreadsheet (the `@OnlyCurrentDoc` line in `Code.gs`).
7. The `.pptx` lands in your Downloads folder.

Every Monday after that: add the new week's rows and click **Reports > Build Monday deck**.

## Good to know

- It needs an internet connection: the slide library loads from cdn.jsdelivr.net when the window opens.
- It reads the columns by position. If you change them, paste the script into Claude and say what changed.
- It needs at least two weeks of data, because the first slide compares this week with last week.
- If the week on the cover is one day off, set the script's time zone (Apps Script: Project Settings > Time zone).
- The scorecard is a picture: you can move and resize it, but not edit the numbers inside.

No warranty: check the numbers in your deck before you send it.
