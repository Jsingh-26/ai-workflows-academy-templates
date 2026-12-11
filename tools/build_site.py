#!/usr/bin/env python3
"""Build the AI Workflows Academy resources site from templates/.

For each video in tools/videos.json it writes:
  site/<slug>/index.html           the resource page
  site/<slug>/copy/index.html      counts a visit, then opens the Google "make a copy" link
  site/<slug>/download/index.html  counts a visit, then downloads the zip
  site/files/<folder>.zip          the template files
And site/index.html lists every video.

Plain HTML, no build step on Vercel. Run: python3 tools/build_site.py
"""
import html
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
VIDEOS = json.loads((ROOT / "tools" / "videos.json").read_text())
CHANNEL = "https://www.youtube.com/@aiworkflowsacademy"

# Vercel Web Analytics: page views only, no cookies. Query strings are dropped before sending.
ANALYTICS = """<script>
window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
window.va('beforeSend', function (e) { try { var u = new URL(e.url); u.search = ''; u.hash = ''; e.url = u.toString(); } catch (x) {} return e; });
</script>
<script defer src="/_vercel/insights/script.js"></script>"""

COPY_JS = """<script>
document.querySelectorAll('.copy').forEach(function (b) {
  b.addEventListener('click', function () {
    var t = document.getElementById(b.dataset.target).innerText;
    navigator.clipboard.writeText(t).then(function () {
      b.textContent = 'Copied'; b.classList.add('done');
      setTimeout(function () { b.textContent = 'Copy'; b.classList.remove('done'); }, 1800);
    });
  });
});
</script>"""


def page(title, body, desc="", noindex=False, extra_head=""):
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{robots}
<link rel="icon" href="/favicon.png">
<link rel="stylesheet" href="/assets/site.css">
{extra_head}
{ANALYTICS}
</head>
<body>
<div class="wrap">
<header class="top"><img src="/assets/logo.png" alt=""><a href="/">AI Workflows Academy</a></header>
{body}
<footer>
Free templates from <a href="{CHANNEL}">AI Workflows Academy</a> on YouTube. Every company and number in them is made up.
Use, change and share them freely (MIT license). This site counts page visits only: no cookies, no names or emails, no sign-up.
</footer>
</div>
</body>
</html>
"""


def codebox(box_id, text, prompt=False):
    cls = "codebox prompt" if prompt else "codebox"
    return (f'<div class="{cls}"><button class="copy" data-target="{box_id}">Copy</button>'
            f'<pre id="{box_id}">{html.escape(text)}</pre></div>')


def prompts_html(md_text):
    """Turn prompts.md into headings, paragraphs and copyable boxes."""
    out, n = [], 0
    blocks = re.split(r"```\n(.*?)\n```", md_text, flags=re.S)
    for i, part in enumerate(blocks):
        if i % 2 == 1:
            n += 1
            out.append(codebox(f"prompt{n}", part, prompt=True))
            continue
        for line in part.splitlines():
            line = line.strip()
            if not line or line.startswith("# "):
                continue
            if line.startswith("## "):
                out.append(f"<h3>{html.escape(line[3:])}</h3>")
            else:
                out.append(f'<p class="note">{html.escape(line)}</p>')
    return "\n".join(out)


def build_video(slug, v):
    folder = ROOT / "templates" / v["folder"]
    zip_name = f'{v["folder"]}.zip'
    (SITE / "files").mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(SITE / "files" / zip_name, "w", zipfile.ZIP_DEFLATED) as z:
        for f in v["zip_files"]:
            info = zipfile.ZipInfo(f'{v["folder"]}/{f}', date_time=(2026, 12, 11, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, (folder / f).read_bytes())

    code = "\n".join(
        f"<h3><code>{html.escape(f)}</code></h3>\n" + codebox(f"file{i}", (folder / f).read_text())
        for i, f in enumerate(v["code_files"]))
    body = f"""
<span class="pill">Free template</span>
<h1>{html.escape(v["title"])}</h1>
<p class="lede">{html.escape(v["tagline"])}</p>
<div class="cta">
  <a class="btn primary" href="/{slug}/copy/">Make my copy</a>
  <a class="btn ghost" href="/{slug}/download/">Download the files (.zip)</a>
</div>
<p class="note">"Make my copy" opens Google Sheets and puts a copy in your own Google account, with the script already inside. No sign-up here.
<a href="{html.escape(v["video_url"])}">{html.escape(v["video_label"])}</a>.</p>

<h2>Get it running</h2>
<ol class="steps">
  <li>Click <b>Make my copy</b>, then <b>Make a copy</b> in Google Sheets.</li>
  <li>In your copy, open the <b>Reports</b> menu and click <b>Build Monday deck</b>. If the menu isn't there yet, reload the page once.</li>
  <li>The first time, Google asks you to authorize the script. It's your own copy, in your own account. On a personal account you may see "Google hasn't verified this app": click <b>Advanced</b>, then continue.</li>
  <li>The editable <code>.pptx</code> lands in your Downloads folder. Every week after that: add the new rows and click once.</li>
</ol>

<h2>Every prompt from the video</h2>
{prompts_html((folder / "prompts.md").read_text())}

<h2>Prefer to paste the script yourself?</h2>
<p class="note">Open any Google Sheet, go to Extensions &gt; Apps Script, replace <code>Code.gs</code> with the first file, then add an HTML file named <code>DeckBuilder</code> with the second. The zip has the sample data and a README with every step.</p>
{code}

<h2>Good to know</h2>
<ul>
  <li>It needs an internet connection: the slide library (PptxGenJS, MIT license) loads from cdn.jsdelivr.net.</li>
  <li>It reads the columns by position. If yours differ, paste the script into Claude and say what changed.</li>
  <li>It needs at least two weeks of data, because the first slide compares this week with last week.</li>
  <li>Check the numbers in your deck before you send it. No warranty.</li>
</ul>
{COPY_JS}
"""
    out = SITE / slug
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page(f'{v["title"]}: free template | AI Workflows Academy', body, v["tagline"]))

    for sub, target, msg in (("copy", v["copy_url"], "Opening Google Sheets so you can make your copy"),
                             ("download", f"/files/{zip_name}", "Starting your download")):
        t = html.escape(target)
        js = json.dumps(target)
        redirect_body = f"""<div class="center">
<h1>{msg}&hellip;</h1>
<p class="lede">If nothing happens in a moment, <a href="{t}">click here</a>.</p>
<p class="note"><a href="/{slug}/">Back to {html.escape(v["title"])}</a></p>
</div>
<script>setTimeout(function () {{ location.replace({js}); }}, 900);</script>
<noscript><meta http-equiv="refresh" content="0; url={t}"></noscript>"""
        d = out / sub
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(f'{v["title"]} | AI Workflows Academy', redirect_body, noindex=True))


def build_index():
    cards = "\n".join(
        f'<div class="card"><a class="title" href="/{s}/">{html.escape(v["title"])}</a>'
        f'<p class="note">{html.escape(v["tagline"])}</p></div>' for s, v in VIDEOS.items())
    body = f"""<h1>Free templates</h1>
<p class="lede">Every workflow from the AI Workflows Academy videos. Built once with AI, then it runs every week with no AI and $0 after setup. No sign-up.</p>
{cards}"""
    (SITE / "index.html").write_text(page("Free templates | AI Workflows Academy", body,
                                          "Free workflow templates from the AI Workflows Academy YouTube channel."))


if __name__ == "__main__":
    for slug, v in VIDEOS.items():
        build_video(slug, v)
    build_index()
    print("built", ", ".join(VIDEOS))
