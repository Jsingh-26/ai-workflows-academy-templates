# Prompts from the video

Paste these into Claude (or any AI chat). You only need AI once, to write or change the script.
After that, the button in your Sheet runs with no AI and costs nothing.

## 1. The first prompt

```
Write a Google Apps Script that builds an editable PowerPoint deck from my Google Sheet.

Data: tab "Sales", headers in row 1, columns in this order: Week (date), Region, Revenue, Orders, Returns, Target. One row per region per week.

Add a menu "Reports" with one item, "Build Monday deck". It opens a small window that builds the deck in the browser with PptxGenJS and downloads a .pptx named by company and week.

Slides, 16:9, for the latest week:
1. Cover: company name and week.
2. Four tiles: revenue, orders, average order, return rate, with % change vs last week.
3. Column chart: revenue vs target by region.
4. Line chart: revenue vs target, all weeks.
5. Table: region, revenue, target, % vs target, orders.
6. "What stood out": four sentences from fixed rules.

Every chart must be a native, editable PowerPoint chart, never an image. No AI or paid service at runtime. Send dates from Apps Script to the browser as text. Colors: green 1F4E46, amber E8A33D. Give me Code.gs and DeckBuilder.html, plus setup steps.
```

## 2. Changes, one sentence at a time

Send these in the same chat, one at a time, and paste the updated files back into Apps Script.

```
On the trend chart, add a third line: the four-week average of revenue.
```
```
Add a slide with a horizontal bar chart of return rate by region, editable in PowerPoint.
```
```
Add a scorecard picture: one card per region with percent of target, green at 100 or more, amber from 90, red below 90.
```
```
Add a slide called Open actions that reads my Actions tab (columns: Action, Owner, Due, Status). Leave out rows marked Done, and show overdue dates in red.
```
```
Add a section called Region deep dive: a divider slide, then one slide per region with that region's twelve-week revenue against target as a line chart.
```

## 3. Getting your own data in

```
My weekly numbers live in [your system]. How do I get them into a Google Sheet automatically, every morning?
```
