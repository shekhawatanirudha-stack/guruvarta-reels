"""Writes docs/notes/index.html (the link-in-bio page) from log/notes.json, newest first.
Usage: python3 engine/notes_index.py"""
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
items = json.load(open(os.path.join(ROOT, "log", "notes.json")))
cards = []
for it in sorted(items, key=lambda x: (x["date"], x["number"]), reverse=True):
    cards.append(f'''<a class="card" href="{html.escape(it["pdf"])}"><span class="n">#{it["number"]}</span>
<span class="t">{html.escape(it["title"])}</span><span class="m">{html.escape(it["subject"])} &middot; {html.escape(it["exams"])}
 &middot; {it["date"]}</span><span class="d">Download PDF</span></a>''')
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Guruvarta free notes</title>
<style>body{{margin:0;background:#fbf8f0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#22262b}}
main{{max-width:560px;margin:0 auto;padding:24px 16px 48px}}h1{{color:#d0392f;margin:0 0 4px;font-size:26px}}
p.sub{{margin:0 0 20px;color:#555;line-height:1.45}}.card{{display:block;background:#fff;border:1px solid #e4dccb;border-left:5px solid #1c2f7a;
border-radius:10px;padding:12px 14px;margin:0 0 12px;text-decoration:none;color:inherit}}.n{{font-weight:700;color:#d0392f;margin-right:6px}}
.t{{font-weight:700;font-size:17px}}.m{{display:block;color:#6b7280;font-size:13px;margin-top:3px}}
.d{{display:inline-block;margin-top:8px;background:#1f8a4c;color:#fff;border-radius:6px;padding:5px 10px;font-size:14px}}
footer{{color:#6b7280;font-size:13px;margin-top:24px}}</style></head><body><main>
<h1>Free one-page notes</h1><p class="sub">JEE and NEET revision sheets by Dr. Anirudha Shekhawat (Guruvarta).
A new sheet every day, each with one solved previous-year question. Follow <b>@guruvarta_classes</b> on Instagram so you do not miss one.</p>
{"".join(cards)}
<footer>Guruvarta &middot; Instagram @guruvarta_classes</footer></main></body></html>'''
os.makedirs(os.path.join(ROOT, "docs", "notes"), exist_ok=True)
open(os.path.join(ROOT, "docs", "notes", "index.html"), "w").write(page)
print("ok", len(items), "sheets")
