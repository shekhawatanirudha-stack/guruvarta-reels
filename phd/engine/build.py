#!/usr/bin/env python3
"""Build one Guruvarta PhD-positions reel from a post.json.

Usage: python3 phd/engine/build.py phd/posts/<date>-<slot>/post.json
Writes: docs/phd/videos/<date>-<slot>-<field_key>.mp4, <post dir>/caption.txt, <post dir>/slides/*.png,
        <post dir>/check_*.png (zone-check frames),
        docs/phd/carousels/<date>-<slot>-<field_key>/1-5.jpg (4:5 slides for carousel posts). Prints a JSON summary. Exits non-zero on any problem.
"""
import sys, os, json, html, datetime, subprocess, asyncio, shutil
sys.path.insert(0, os.path.dirname(__file__))
from art import mascot, doodle, flag, icon, emblem, COUNTRY_NAMES

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FONTS = os.path.join(ROOT, "build", "fonts", "node_modules", "@fontsource")
LOGO = os.path.join(ROOT, "phd", "assets", "logo.png")
INK, PAPER, CORAL, GREY = "#111111", "#FFFBF0", "#FF6B4A", "#4A4A4A"
H = "font-family:'Bricolage Grotesque',sans-serif;font-weight:800"
C = "font-family:'Caveat',cursive;font-weight:700"
I = "font-family:'Inter',sans-serif"
CARD = f"background:#fff;border:3px solid {INK};border-radius:24px;box-shadow:8px 8px 0 {INK}"
ROOTSTYLE = f"width:1080px;height:1350px;box-sizing:border-box;padding:56px 64px;display:flex;flex-direction:column;position:relative;overflow:hidden;color:{INK}"
MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
MONL = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
e = html.escape


def fail(msg):
    print(json.dumps({"ok": False, "error": msg})); sys.exit(1)


# ---------------- validation ----------------
def load(path):
    post = json.load(open(path))
    fields = json.load(open(os.path.join(ROOT, "phd", "fields.json")))["fields"]
    if post.get("field_key") not in fields: fail(f"unknown field_key {post.get('field_key')}")
    f = fields[post["field_key"]]
    post.setdefault("accent", f["accent"]); post.setdefault("mascot", f["mascot"])
    post.setdefault("field_name", f["name"]); post.setdefault("field_short", f["short"])
    post.setdefault("techniques", f["techniques"])
    d0 = datetime.date.fromisoformat(post["date"])
    P = post["positions"]
    if len(P) != 6: fail(f"need exactly 6 positions, got {len(P)}")
    for i, p in enumerate(P):
        for k in ("flag", "city", "deadline", "inst", "topic", "salary", "link_short", "link_full"):
            if not str(p.get(k, "")).strip(): fail(f"position {i+1}: missing {k}")
        dl = datetime.date.fromisoformat(p["deadline"])
        if dl <= d0: fail(f"position {i+1} ({p['inst']}): deadline {dl} is not after post date {d0}")
        if not p["link_full"].startswith("https://"): fail(f"position {i+1}: link_full must start with https://")
        if len(p["inst"]) > 40: fail(f"position {i+1}: inst longer than 40 chars, shorten it")
        if len(p["topic"]) > 115: fail(f"position {i+1}: topic longer than 115 chars, shorten it")
        if len(p["link_short"]) > 36: fail(f"position {i+1}: link_short longer than 36 chars")
        if len(p["salary"]) > 34: fail(f"position {i+1}: salary longer than 34 chars")
        p.setdefault("country", COUNTRY_NAMES.get(p["flag"], p["flag"]))
        p["_dl"] = dl
    if [p["_dl"] for p in P] != sorted(p["_dl"] for p in P): fail("positions must be sorted by deadline")
    return post


def dl_label(d): return f"{d.day} {MON[d.month-1]}"
def dl_short(d): return f"{d.day} {MONL[d.month-1][:3]}"
def dl_long(d): return f"{d.day} {MONL[d.month-1][:3]} {d.year}"


# ---------------- slides ----------------
def header(n, logo):
    return f'''<div style="display:flex;align-items:center;justify-content:space-between">
<div style="display:flex;align-items:center;gap:16px"><img src="{logo}" alt="" style="width:68px;height:68px;border-radius:16px;border:3px solid {INK};display:block"/>
<div style="display:flex;flex-direction:column;gap:2px"><span style="{H};font-size:32px;line-height:1">Guruvarta</span><span style="{I};font-weight:600;font-size:19px;opacity:.75">PhD Guidance</span></div></div>
<div style="{I};font-weight:700;font-size:22px;background:#fff;border:3px solid {INK};border-radius:999px;padding:8px 22px;box-shadow:4px 4px 0 {INK}">{n} / 5</div></div>'''


def slide1(post, logo):
    A = post["accent"]
    first = dl_short(post["positions"][0]["_dl"])
    name = e(post["field_name"])
    size = 118 if len(post["field_name"]) <= 12 else (100 if len(post["field_name"]) <= 22 else 88)
    chips = (f'<div style="display:flex;align-items:center;gap:10px;{I};font-weight:700;font-size:26px;background:#fff;border:3px solid #111;border-radius:999px;padding:12px 24px;box-shadow:5px 5px 0 #111;transform:rotate(-4deg);white-space:nowrap">{icon("wallet",28)}Monthly salary</div>'
             f'<div style="display:flex;align-items:center;gap:10px;{I};font-weight:700;font-size:26px;background:{A};border:3px solid #111;border-radius:999px;padding:12px 24px;box-shadow:5px 5px 0 #111;transform:rotate(3deg);white-space:nowrap">{icon("link",28)}Application links</div>'
             f'<div style="display:flex;align-items:center;gap:10px;{I};font-weight:700;font-size:26px;background:#fff;border:3px solid #111;border-radius:999px;padding:12px 24px;box-shadow:5px 5px 0 #111;transform:rotate(-2deg);white-space:nowrap">{flag(post["positions"][0]["flag"],40,27,"c")}Country + flag</div>')
    return f'''<div class="paper" style="{ROOTSTYLE}">{header(1, logo)}
<div style="display:flex;justify-content:space-between;align-items:flex-start;margin-top:64px;gap:20px">
<h1 style="margin:0;{H};font-size:{size}px;line-height:.98;letter-spacing:-2px;width:700px"><span style="background:{A};border:3px solid #111;border-radius:18px;padding:0 16px;box-shadow:6px 6px 0 #111;display:inline-block;transform:rotate(-2deg)">Funded</span><br/>PhD Positions in {name}</h1>
<div style="margin-top:30px;transform:rotate(6deg)">{mascot(post["mascot"], A, 230)}</div></div>
<div style="display:flex;flex-wrap:wrap;gap:22px 26px;margin-top:64px">{chips}</div>
<div style="margin-top:auto;background:{INK};color:#fff;border-radius:24px;padding:34px 38px;box-shadow:8px 8px 0 {A};display:flex;flex-direction:column;gap:14px">
<div style="{H};font-size:44px;line-height:1.05">Positions, advice &amp; research papers. <span style="color:{A}">Every day.</span></div>
<div style="{I};font-weight:500;font-size:25px;line-height:1.45;color:#E8E8E8">We are a group of 50+ researchers working across the world. Feel free to follow <b style="color:#fff">@guruvarta_phd</b></div></div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:34px">
<span style="{C};font-size:50px;color:{CORAL};transform:rotate(-3deg);display:inline-block">first deadline: {first}!</span>
<div style="{I};font-weight:800;font-size:26px;background:{INK};color:#fff;border-radius:999px;padding:16px 34px;display:flex;align-items:center;gap:12px">Swipe <span style="font-size:30px">&#8594;</span></div></div></div>'''


def pos_card(p, A, k, soonest):
    rot = [5, -4, 4, -5, 4, -4][k]
    bg, col = (CORAL, "#fff") if soonest else ((A, INK) if k >= 3 else ("#fff", INK))
    return f'''<div style="{CARD};padding:24px 30px;position:relative;display:flex;flex-direction:column;gap:6px">
<div style="position:absolute;top:-18px;right:26px;transform:rotate({rot}deg);background:{bg};color:{col};border:3px solid #111;border-radius:14px;padding:8px 18px;box-shadow:4px 4px 0 #111;display:flex;flex-direction:column;align-items:center;line-height:1">
<span style="{I};font-weight:700;font-size:15px;letter-spacing:1.5px">DEADLINE</span><span style="{H};font-size:34px">{dl_label(p["_dl"])}</span></div>
<div style="display:flex;align-items:center;gap:12px">{flag(p["flag"],54,36,str(k))}<span style="{I};font-weight:700;font-size:24px">{e(p["country"])} · {e(p["city"])}</span></div>
<div class="inst" style="{H};font-size:40px;line-height:1.08;margin-top:6px;padding-right:150px">{e(p["inst"])}</div>
<div style="{I};font-weight:500;font-size:24px;line-height:1.3;color:#3A3A3A">{e(p["topic"])}</div>
<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:10px">
<div style="display:flex;align-items:center;gap:10px;background:{A};border:2.5px solid #111;border-radius:999px;padding:8px 18px;{I};font-weight:800;font-size:24px">{icon("wallet",26)}{e(p["salary"])}</div>
<div style="display:flex;align-items:center;gap:10px;background:#F2EEE3;border:2.5px solid #111;border-radius:999px;padding:8px 18px;{I};font-weight:600;font-size:21px">{icon("link",22)}{e(p["link_short"])}</div></div></div>'''


def positions_slide(n, post, logo, cards, pre, hl, hl_col, offset):
    A = post["accent"]
    return f'''<div class="paper" style="{ROOTSTYLE}">{header(n, logo)}
<div style="position:absolute;top:140px;right:56px;transform:rotate(8deg)">{doodle(post["mascot"], A)}</div>
<h2 style="margin:34px 0 0 0;{H};font-size:76px;line-height:1.02;letter-spacing:-1px;width:780px">{e(pre)}<br/><span style="background:{hl_col};border:3px solid #111;border-radius:14px;padding:0 14px;box-shadow:5px 5px 0 #111;display:inline-block;transform:rotate(-1.5deg);margin-top:8px">{e(hl)}</span></h2>
<div style="display:flex;flex-direction:column;gap:22px;margin-top:28px">{"".join(pos_card(c, A, offset+i, offset+i == 0) for i, c in enumerate(cards))}</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end">
<span style="{I};font-weight:600;font-size:20px;color:{GREY}">Salaries are approximate. Check every official ad.</span>
<span style="{C};font-size:40px;transform:rotate(-3deg);display:inline-block">full links in caption &#8594;</span></div></div>'''


def spotlight_index(post):
    """Position shown big in the spotlight opening: post["spotlight"] (0-5) if set, else the first one whose salary
    states an amount (has a digit), else the soonest."""
    P = post["positions"]
    if isinstance(post.get("spotlight"), int) and 0 <= post["spotlight"] < 6: return post["spotlight"]
    for i, p in enumerate(P):
        if any(ch.isdigit() for ch in p["salary"]): return i
    return 0


def spotlight_slide(post, logo):
    """15 Dec A/B: post.json "intro": "spotlight" opens on ONE position in phone-size type (country, salary, deadline)
    for 3 s, then the usual position slides. Every earlier test kept a dense 3-card frame at 0 s and skip stayed 80-92%."""
    A = post["accent"]; P = post["positions"]; k = spotlight_index(post); p = P[k]
    sal = e(p["salary"]); ss = 58 if len(p["salary"]) <= 22 else 48
    cs = 110 if len(p["country"]) <= 12 else 84
    return f'''<div class="paper" style="{ROOTSTYLE}">
<div style="display:flex;align-items:center;justify-content:space-between">
<div style="display:flex;align-items:center;gap:16px"><img src="{logo}" alt="" style="width:68px;height:68px;border-radius:16px;border:3px solid {INK};display:block"/>
<div style="display:flex;flex-direction:column;gap:2px"><span style="{H};font-size:32px;line-height:1">Guruvarta</span><span style="{I};font-weight:600;font-size:19px;opacity:.75">PhD Guidance</span></div></div>
<div style="{I};font-weight:800;font-size:26px;background:{CORAL};color:#fff;border:3px solid {INK};border-radius:999px;padding:10px 24px;box-shadow:4px 4px 0 {INK};transform:rotate(3deg)">OPEN NOW</div></div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly">
<div style="display:flex;align-items:center;gap:30px">{flag(p["flag"],195,130,"s")}
<div style="{H};font-size:{cs}px;line-height:.95;letter-spacing:-2px">{e(p["country"])}</div></div>
<div><div style="{H};font-size:68px;line-height:1.02">Funded PhD in {e(post["field_short"])}</div>
<div style="{I};font-weight:700;font-size:38px;line-height:1.25;margin-top:14px;color:#2A2A2A">{e(p["inst"])}</div></div>
<div style="display:flex"><div style="display:flex;align-items:center;gap:18px;background:{A};border:3px solid #111;border-radius:26px;padding:20px 30px;box-shadow:7px 7px 0 #111;transform:rotate(-1.5deg);{H};font-size:{ss}px;line-height:1.05;max-width:900px">{icon("wallet",56)}<span>{sal}</span></div></div>
<div style="{H};font-size:88px;line-height:1">Apply by <span style="color:{CORAL}">{dl_short(p["_dl"])}</span></div></div>
<div style="display:flex;justify-content:space-between;align-items:flex-end">
<span style="{C};font-size:54px;transform:rotate(-3deg);display:inline-block">+5 more open now &#8594;</span>
<div style="transform:rotate(6deg)">{mascot(post["mascot"], A, 170)}</div></div></div>'''


def tip_card(A, ic, title, lines):
    li = "".join(f'<li style="margin:0 0 6px 0">{l}</li>' for l in lines)
    return f'''<div style="{CARD};padding:24px 28px;display:flex;gap:22px;align-items:flex-start">
<div style="flex:none;width:76px;height:76px;border-radius:50%;background:{A};border:3px solid #111;display:flex;align-items:center;justify-content:center">{icon(ic,38)}</div>
<div style="display:flex;flex-direction:column;gap:8px;min-width:0"><div style="{H};font-size:34px;line-height:1.05">{title}</div>
<ul style="margin:0;padding-left:22px;{I};font-weight:500;font-size:21px;line-height:1.38;color:#2A2A2A">{li}</ul></div></div>'''


def slide4(post, logo):
    A = post["accent"]
    return f'''<div class="paper" style="{ROOTSTYLE}">{header(4, logo)}
<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:28px">
<h2 style="margin:0;{H};font-size:72px;line-height:1.02;letter-spacing:-1px;width:690px"><span style="background:{A};border:3px solid #111;border-radius:14px;padding:0 12px;box-shadow:5px 5px 0 #111;display:inline-block;transform:rotate(-1.5deg)">Email, CV &amp; SOP</span><br/>that get replies</h2>
<div style="position:relative;width:250px;height:230px"><div style="position:absolute;right:0;bottom:0;transform:rotate(-5deg)">{mascot(post["mascot"], A, 160, wink=True)}</div>
<div style="position:absolute;left:0;top:0;transform:rotate(-8deg);background:#fff;border:3px solid #111;border-radius:22px;padding:6px 16px;box-shadow:4px 4px 0 #111;{C};font-size:36px;color:{CORAL}">pro tips!</div></div></div>
<div style="display:flex;flex-direction:column;gap:30px;margin-top:34px">
{tip_card(A, "mail", "Email to the supervisor", ['Subject: <b>&#8220;Prospective PhD student · [topic] · [name]&#8221;</b>', '5–6 lines: who you are, one paper of theirs you read, your matching skill, one question about the position', 'Attach your CV as a PDF'])}
{tip_card(A, "doc", "Academic CV (max 2 pages)", ['Education, research projects, papers and posters, awards', f'Techniques that matter in {e(post["field_short"])}: {e(post["techniques"])}', 'Start each line with a result, not a duty'])}
{tip_card(A, "pen", "SOP (1–1.5 pages)", ['The question that drives you, what you did in your MSc and what you found', 'Why this lab, and your goal', 'One SOP per position. No life story.'])}
</div><div style="margin-top:auto;display:flex;justify-content:flex-end"><span style="{C};font-size:40px;transform:rotate(-2deg);display:inline-block">save this for later &#8594;</span></div></div>'''


def slide5(post, logo):
    A = post["accent"]
    def card(ic, label, rot, bg):
        return f'<div style="{CARD};background:{bg};padding:26px 20px;display:flex;flex-direction:column;align-items:center;gap:14px;transform:rotate({rot}deg);width:250px;box-sizing:border-box">{icon(ic,52)}<span style="{H};font-size:34px;text-align:center;line-height:1.05">{label}</span></div>'
    return f'''<div class="paper-acc" style="{ROOTSTYLE}">{header(5, logo)}
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:50px">
<h2 style="margin:0;{H};font-size:104px;line-height:.98;letter-spacing:-2px;width:640px">Follow for daily PhD openings</h2>
<div style="transform:rotate(5deg);margin-right:10px">{mascot(post["mascot"], "#ffffff", 250, wave=True)}</div></div>
<p style="margin:40px 0 0 0;{I};font-weight:600;font-size:30px;line-height:1.45;width:860px">PhD positions, advice and research papers, daily. From a group of 50+ researchers working across the world.</p>
<div style="display:flex;justify-content:space-between;margin-top:64px;padding:0 6px">{card("bookmark","Save","-5","#fff")}{card("send","Share","3","#fff")}{card("chat","Comment<br/>&#8220;PhD&#8221;","-3",PAPER)}</div>
<div style="margin-top:auto;display:flex;flex-direction:column;align-items:center;gap:16px">
<div style="background:{INK};color:#fff;border-radius:999px;padding:14px 40px 14px 16px;display:flex;align-items:center;gap:20px;box-shadow:6px 6px 0 #fff">
<img src="{logo}" alt="" style="width:64px;height:64px;border-radius:50%;border:3px solid #fff;display:block"/><span style="{H};font-size:42px">Follow @guruvarta_phd</span></div>
<span style="{C};font-size:42px;transform:rotate(-2deg);display:inline-block">all apply links in the caption</span></div></div>'''


def titles(post):
    P = post["positions"]; d0 = datetime.date.fromisoformat(post["date"])
    days = (P[2]["_dl"] - d0).days
    hl1 = post.get("title1") or ("the next week" if days <= 7 else "the next 2 weeks" if days <= 14 else "the next 3 weeks" if days <= 21 else f"first {dl_short(P[0]['_dl'])}")
    last = P[5]["_dl"]
    hl2 = post.get("title2") or f"till {last.day} {MONL[last.month-1]}"
    return hl1, hl2


def page(body, accent):
    ff = "".join(f"@font-face{{font-family:'{fam}';font-weight:{wt};src:url('file://{FONTS}/{f}') format('woff2')}}" for fam, wt, f in
                 [("Bricolage Grotesque", 800, "bricolage-grotesque/files/bricolage-grotesque-latin-800-normal.woff2"),
                  ("Caveat", 700, "caveat/files/caveat-latin-700-normal.woff2")] +
                 [("Inter", w, f"inter/files/inter-latin-{w}-normal.woff2") for w in (500, 600, 700, 800)])
    dots = "background-image:radial-gradient(rgba(17,17,17,.16) 1.7px, transparent 1.8px);background-size:30px 30px"
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{ff}body{{margin:0}}'
            f'.paper{{background-color:{PAPER};{dots}}}.paper-acc{{background-color:{accent};{dots}}}</style></head><body>{body}</body></html>')


def hook_top(post):
    """Bold hook banner above the card, visible from frame 0 (reviewer 2026-12-06: 82-92% of viewers skipped
    in the first 3 s while the first frame was an empty background). Text between *stars* gets the accent colour.
    Override with post["hook_top"] (max 60 chars); default: '6 funded <field> PhDs · first deadline <date>'."""
    t = post.get("hook_top") or f"6 funded {post['field_short']} PhDs · *first deadline {dl_short(post['positions'][0]['_dl'])}*"
    if len(t.replace("*", "")) > 60: fail("hook_top longer than 60 chars")
    parts = t.split("*")
    return "".join(f'<span style="color:{post["accent"]};white-space:nowrap">{e(s)}</span>' if i % 2 else e(s) for i, s in enumerate(parts))


def bg_page(post):
    ff = (f"@font-face{{font-family:'Caveat';font-weight:700;src:url('file://{FONTS}/caveat/files/caveat-latin-700-normal.woff2')}}"
          f"@font-face{{font-family:'Bricolage Grotesque';font-weight:800;src:url('file://{FONTS}/bricolage-grotesque/files/bricolage-grotesque-latin-800-normal.woff2')}}")
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{ff}body{{margin:0}}
#r{{width:1080px;height:1920px;position:relative;background-color:{PAPER};background-image:radial-gradient(rgba(17,17,17,.16) 1.7px,transparent 1.8px);background-size:30px 30px;font-family:'Caveat';font-weight:700;color:#111}}
.top{{position:absolute;left:60px;right:60px;top:282px;height:140px;display:flex;align-items:center;gap:22px;background:#111;color:#fff;border-radius:26px;padding:0 28px;box-sizing:border-box;box-shadow:7px 7px 0 {post["accent"]};transform:rotate(-1deg)}}
.top img{{width:76px;height:76px;border-radius:18px;border:3px solid #fff;flex:none}}
.top span{{font-family:'Bricolage Grotesque';font-weight:800;font-size:50px;line-height:1.04;letter-spacing:-.5px}}
.bot{{position:absolute;left:0;right:0;top:1592px;text-align:center;font-size:50px}}
.bot span{{display:inline-block;transform:rotate(-1.5deg);background:{post["accent"]};border:3px solid #111;border-radius:999px;padding:2px 26px;box-shadow:5px 5px 0 #111}}
</style></head><body><div id="r"><div class="top"><img src="file://{LOGO}"><span id="hk">{hook_top(post)}</span></div>
<div class="bot"><span>positions · advice · research papers, daily</span></div></div></body></html>'''


def chrome_path():
    for c in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"):
        if os.path.exists(c): return c
    return None


async def render_all(htmls, bg_html, outdir):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        kw = {"args": ["--allow-file-access-from-files"]}
        if chrome_path(): kw["executable_path"] = chrome_path()
        b = await p.chromium.launch(**kw)
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        problems = []
        for i, h in enumerate(htmls):
            fn = os.path.join(outdir, f"slide{i+1}.html"); open(fn, "w").write(h)
            await pg.goto("file://" + fn); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(250)
            sh = await pg.evaluate("document.body.firstElementChild.scrollHeight")
            if sh > 1350: problems.append(f"slide {i+1} overflows by {sh-1350}px (shorten topics or names)")
            wide = await pg.evaluate("[...document.querySelectorAll('.inst')].filter(x=>x.scrollWidth>x.clientWidth+2).map(x=>x.textContent)")
            if wide: problems.append(f"slide {i+1}: institution name too wide: {wide}")
            await pg.screenshot(path=os.path.join(outdir, f"slide{i+1}.png"), clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
        pg2 = await b.new_page(viewport={"width": 1080, "height": 1920})
        fn = os.path.join(outdir, "bg.html"); open(fn, "w").write(bg_html)
        await pg2.goto("file://" + fn); await pg2.evaluate("document.fonts.ready"); await pg2.wait_for_timeout(250)
        hk = await pg2.evaluate("document.getElementById('hk').getClientRects().length")
        if hk > 2: problems.append("hook_top wraps to more than 2 lines: shorten it")
        await pg2.screenshot(path=os.path.join(outdir, "bg.png"))
        await b.close()
        return problems


def encode(outdir, out_mp4, check_prefix, open_on_positions=False, intro=None):
    import numpy as np
    from PIL import Image
    FPS, W, Hh, X, Y, SW, SH = 30, 1080, 1920, 60, 440, 880, 1100
    bg = np.array(Image.open(os.path.join(outdir, "bg.png")).convert("RGB"))
    sl = [np.array(Image.open(os.path.join(outdir, f"slide{i}.png")).convert("RGB").resize((SW, SH), Image.LANCZOS)) for i in range(1, 6)]
    holds, TR, RISE = [2.0, 6.0, 6.0, 5.5, 5.0], 0.6, 0.55  # 7 Dec: slide 1 cut to 2 s so the positions appear before the 3 s skip point (88-96% skipped in 3 s)
    if open_on_positions or intro == "spotlight":  # 9 Dec A/B: post.json "open": "positions" drops the title slide, so frame 0 already shows 3 real positions
        sl = sl[1:]; holds = [6.5, 6.0, 5.5, 5.0]
    if intro == "spotlight":  # 15 Dec A/B: one position in big type for 3 s, then the position slides (28.4 s)
        sp = np.array(Image.open(os.path.join(outdir, "spotlight.png")).convert("RGB").resize((SW, SH), Image.LANCZOS))
        sl = [sp] + sl; holds = [3.0] + holds
    segs, t = [], 0
    for i, h in enumerate(holds):
        segs.append(("hold", i, t, t + h)); t += h
        if i < len(holds) - 1: segs.append(("tr", i, t, t + TR)); t += TR
    N = round(t * FPS)
    eo = lambda u: 1 - (1 - u) ** 3
    eio = lambda u: 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2
    black = np.zeros((SH + 8, SW + 8, 3), np.uint8)
    ZT, Z0 = 0.9, 1.12  # 11 Dec A/B: post.json "intro": "zoom" punches the card in from 112% to 100% over 0.9 s, top edge fixed, (motion at frame 0;
    # banner wording A/B on 11 Dec left skip at 88% in both arms, so the next test is movement, not words)
    def frame(tt):
        f = bg.copy(); y = Y  # card in place from frame 0 (the old 0.55 s rise left frame 0 empty)
        win = np.empty((SH, SW, 3), np.uint8)
        for kind, i, a, b in segs:
            if a <= tt < b or (kind == "hold" and i == len(holds) - 1 and tt >= a):
                if kind == "hold": win[:] = sl[i]
                else:
                    off = int(round(SW * eio((tt - a) / TR))); win[:, :SW - off] = sl[i][:, off:]; win[:, SW - off:] = sl[i + 1][:, :off]
                break
        def put(arr, x0, y0):
            h, w = arr.shape[:2]; ys, ye = max(y0, 0), min(y0 + h, Hh)
            if ys < ye: f[ys:ye, x0:x0 + w] = arr[ys - y0:ye - y0]
        if intro == "zoom" and tt < ZT:
            z = Z0 - (Z0 - 1) * eo(tt / ZT)
            zw, zh = int(round((SW + 8) * z)) // 2 * 2, int(round((SH + 8) * z)) // 2 * 2
            card = np.zeros((SH + 8, SW + 8, 3), np.uint8); card[4:4 + SH, 4:4 + SW] = win
            card = np.array(Image.fromarray(card).resize((zw, zh), Image.BILINEAR))
            sh = np.array(Image.fromarray(black).resize((zw, zh), Image.BILINEAR))
            cx, cy = X - 4 + (SW + 8) // 2, y - 4 + (SH + 8) // 2
            x0, y0 = cx - zw // 2, y - 4  # top edge fixed so the hook banner above stays fully visible
            def putc(arr, x0, y0):
                h, w = arr.shape[:2]; xs, xe, ys, ye = max(x0, 0), min(x0 + w, W), max(y0, 0), min(y0 + h, Hh)
                f[ys:ye, xs:xe] = arr[ys - y0:ye - y0, xs - x0:xe - x0]
            putc(sh, x0 + 16, y0 + 16); putc(card, x0, y0)
            return f
        put(black, X - 4 + 16, y - 4 + 16); put(black, X - 4, y - 4); put(win, X, y)
        return f
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{Hh}", "-r", str(FPS), "-i", "-",
                          "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_mp4], stdin=subprocess.PIPE)
    for n in range(N):
        fr = frame(n / FPS); p.stdin.write(fr.tobytes())
        if n in (int(1 * FPS), int(10 * FPS)):
            img = Image.fromarray(fr)
            from PIL import ImageDraw
            ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
            for r in ([0, 0, 1080, 262], [950, 1240, 1080, 1740], [0, 1740, 1080, 1920]): d.rectangle(r, fill=(255, 0, 0, 70))
            Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB").save(f"{check_prefix}_{n//FPS}s.png")
    p.stdin.close(); p.wait()
    if p.returncode: fail("ffmpeg failed")
    return N, t


AUDIO = os.path.join(ROOT, "phd", "assets", "bg_audio.m4a")


def add_audio(mp4, dur):
    """Lay the owner's background track under the reel (from its start, faded in/out). Every reel must have it."""
    if not os.path.exists(AUDIO): fail("phd/assets/bg_audio.m4a missing: every reel needs the background audio")
    tmp = mp4 + ".tmp.mp4"
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-stream_loop", "-1", "-i", AUDIO, "-map", "0:v", "-map", "1:a",
                        "-af", f"volume=0.85,afade=t=in:st=0:d=0.4,afade=t=out:st={max(dur-1.8,0):.2f}:d=1.8",
                        "-t", f"{dur:.2f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", tmp])
    if r.returncode: fail("adding background audio failed")
    os.replace(tmp, mp4)
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=codec_name", "-of", "csv=p=0", mp4], capture_output=True, text=True)
    if "aac" not in probe.stdout: fail("reel has no audio stream after mixing")


# ---------------- caption ----------------
def flag_emoji(code):
    code = "GB" if code == "UK" else code
    return "".join(chr(0x1F1E6 + ord(c) - 65) for c in code) if len(code) == 2 and code.isalpha() else ""


def caption(post):
    P = post["positions"]; f = post["field_short"]
    def block(p):
        lines = [f"{flag_emoji(p['flag'])} {p['inst']}, {p['country']}", p["topic"], f"💶 {p['salary']}", f"⏰ {dl_long(p['_dl'])}" + (f", {p['deadline_note']}" if p.get("deadline_note") else ""), f"🔗 {p['link_full']}"]
        if p.get("note"): lines.append(f"({p['note']})")
        return "\n".join(lines)
    def build(with_topic=True):
        bl = lambda p: block(p) if with_topic else "\n".join(l for j, l in enumerate(block(p).split("\n")) if j != 1)
        hl1, hl2 = titles(post)
        parts = [post["hook"], (f"🔴 FIRST DEADLINE: {hl1[6:].upper()}" if hl1.startswith("first ") else f"🔴 CLOSING FIRST: {hl1.upper()}" if hl1.startswith("by ") else f"🔴 CLOSING IN {hl1.upper()}"), *[bl(p) for p in P[:3]], "🔵 MORE TIME", *[bl(p) for p in P[3:]],
                 "📌 Bonus: the last part of this reel shows how to write the supervisor email, CV and SOP that get replies.",
                 "👋 About us: Guruvarta is a group of 50+ researchers working across the world. We post PhD positions, advice and research papers every day.",
                 f"💬 Comment \"PhD {f}\" and tell us your subfield\n📤 Share this with a friend who's applying\n➕ Follow @guruvarta_phd for daily openings",
                 "⚠️ Salaries are approximate and may change. Always check eligibility, fees and pay in the official ad before you apply.",
                 " ".join(post["hashtags"][:6])]
        return "\n\n".join(parts)
    c = build(True)
    if len(c) > 2150: c = build(False)
    if len(c) > 2150: fail(f"caption too long ({len(c)} chars): shorten link_full (use shorter official URLs) or notes")
    return c


def main():
    if len(sys.argv) < 2: fail("usage: build.py post.json")
    path = os.path.abspath(sys.argv[1]); post = load(path)
    if not post.get("hook") or len(post.get("hashtags", [])) < 6: fail("post needs a hook and 6 hashtags")
    if not os.path.isdir(FONTS): fail("fonts missing: run phd/engine/setup.sh first")
    pdir = os.path.dirname(path); sdir = os.path.join(pdir, "slides"); os.makedirs(sdir, exist_ok=True)
    logo = "file://" + LOGO; A = post["accent"]; P = post["positions"]
    hl1, hl2 = titles(post)
    htmls = [page(slide1(post, logo), A),
             page(positions_slide(2, post, logo, P[:3], "First deadline:" if hl1.startswith("first ") else "Closing first:" if hl1.startswith("by ") else "Closing in", hl1[6:] if hl1.startswith("first ") else hl1, CORAL, 0), A),
             page(positions_slide(3, post, logo, P[3:], "More time:", hl2, A, 3), A),
             page(slide4(post, logo), A), page(slide5(post, logo), A)]
    if post.get("intro") not in (None, "zoom", "spotlight"): fail("intro must be zoom or spotlight")
    extra = [page(spotlight_slide(post, logo), A)] if post.get("intro") == "spotlight" else []
    problems = asyncio.run(render_all(htmls + extra, bg_page(post), sdir))
    if problems: fail("; ".join(problems))
    if extra: os.replace(os.path.join(sdir, "slide6.png"), os.path.join(sdir, "spotlight.png"))
    name = f"{post['date']}-{post['slot']}-{post['field_key']}.mp4"
    out = os.path.join(ROOT, "docs", "phd", "videos", name); os.makedirs(os.path.dirname(out), exist_ok=True)
    N, dur = encode(sdir, out, os.path.join(pdir, "check"), post.get("open") == "positions", post.get("intro"))
    add_audio(out, dur)
    cap = caption(post); open(os.path.join(pdir, "caption.txt"), "w").write(cap)
    # 4:5 JPEGs of the 5 slides for carousel posts (create_carousel_post accepts collaborators; reels via the API do not)
    from PIL import Image
    cdir = os.path.join(ROOT, "docs", "phd", "carousels", name[:-4]); os.makedirs(cdir, exist_ok=True)
    for i in range(1, 6):
        Image.open(os.path.join(sdir, f"slide{i}.png")).convert("RGB").save(os.path.join(cdir, f"{i}.jpg"), "JPEG", quality=90)
    for fn in os.listdir(sdir):
        if fn.endswith(".html"): os.remove(os.path.join(sdir, fn))
    print(json.dumps({"ok": True, "video": f"phd/videos/{name}", "frames": N, "seconds": round(dur, 2), "caption_chars": len(cap),
                      "carousel": [f"phd/carousels/{name[:-4]}/{i}.jpg" for i in range(1, 6)],
                      "checks": ["check_1s.png", "check_10s.png"]}))


if __name__ == "__main__":
    main()
