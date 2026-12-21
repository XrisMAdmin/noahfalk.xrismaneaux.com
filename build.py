"""Builds index.html from episodes.json.  Run: python3 build.py

To add a finished episode: put a 900x1600 still in assets/ and give the episode
"image", "alt" and "yt" (the YouTube video id) in episodes.json. The page itself
unlocks the player at 18:00 Amsterdam time on the episode's date.
"""
import json, html
from datetime import date

YT = "https://www.youtube.com/@NoahFalk.xrismaneaux"
e = html.escape
eps = json.load(open("episodes.json", encoding="utf-8"))

def day(d):
    x = date.fromisoformat(d)
    return f"{x:%a} {x.day} {x:%b}"

def release(d):                       # 18:00 in Amsterdam, summer or winter time
    from datetime import datetime
    from zoneinfo import ZoneInfo
    y, m, dd = map(int, d.split("-"))
    return datetime(y, m, dd, 18, tzinfo=ZoneInfo("Europe/Amsterdam")).isoformat()

def card(x):
    return f'''<article class="ep" id="ep{x['n']}" data-release="{release(x['date'])}" data-yt="{x['yt']}" data-title="{e(x['title'])}">
  <div class="frame"><img src="assets/{x['image']}" alt="{e(x['alt'])}" width="900" height="1600" loading="lazy"></div>
  <div class="copy">
    <h3>{e(x['title'])}</h3>
    <p class="src">Episode {x['n']}, from {e(x['source'])}</p>
    <p>{e(x['text'])}</p>
    <p class="role">Noah is {e(x['role'])}.</p>
    <p class="state"><span class="when">Premieres {day(x['date'])}, 18:00 Amsterdam time</span></p>
  </div>
</article>'''

def row(x):
    return f'''<li data-release="{release(x['date'])}">
  <span class="num">{x['n']}</span>
  <div><h3>{e(x['title'])}</h3><p>{e(x['text'])}</p></div>
  <p class="meta">Noah is {e(x['role'])}<br><span>{e(x['source'])}</span></p>
  <p class="when">{day(x['date'])}</p>
</li>'''

ready = [x for x in eps if x.get("yt")]
later = [x for x in eps if not x.get("yt")]
upcoming = "" if not later else f'''<section class="wrap" id="season">
<h2>Still to come</h2>
<p class="lead">A new episode every other day.</p>
<ol class="rows">
{chr(10).join(map(row, later))}
</ol>
</section>'''

page = open("template.html", encoding="utf-8").read()
page = (page.replace("{{CARDS}}", "\n".join(map(card, ready)))
            .replace("{{UPCOMING}}", upcoming).replace("{{YT}}", YT))
open("index.html", "w", encoding="utf-8").write(page)
print(len(ready), "ready,", len(later), "to come")
