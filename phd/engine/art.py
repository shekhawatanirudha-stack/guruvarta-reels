"""SVG art for the Guruvarta PhD reels: mascots, field emblems, doodles, flags, icons. No emoji anywhere."""
INK = "#111111"
CORAL = "#FF6B4A"


# ---------------- field emblems (drawn in a 0..60 box) ----------------
def emblem(kind, fill="#fff"):
    s = 'stroke="#111" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'
    E = {
        "chip": f'<rect x="12" y="12" width="36" height="36" rx="6" fill="{fill}" {s}/><rect x="22" y="22" width="16" height="16" rx="2" fill="#111"/>'
                + "".join(f'<path d="M{x} 4V12M{x} 48V56M4 {x}H12M48 {x}H56" {s}/>' for x in (22, 30, 38)),
        "dna": f'<path d="M18 4 C42 18 18 42 42 56" fill="none" {s}/><path d="M42 4 C18 18 42 42 18 56" fill="none" {s}/>'
               '<path d="M22 12H38M20 30H40M22 48H38" stroke="#111" stroke-width="3"/>',
        "atom": f'<ellipse cx="30" cy="30" rx="26" ry="10" fill="none" {s}/><ellipse cx="30" cy="30" rx="26" ry="10" fill="none" {s} transform="rotate(60 30 30)"/>'
                f'<ellipse cx="30" cy="30" rx="26" ry="10" fill="none" {s} transform="rotate(-60 30 30)"/><circle cx="30" cy="30" r="6" fill="{CORAL}" {s}/>',
        "pi": f'<path d="M10 18 Q14 12 22 12 H52" fill="none" {s} stroke-width="6"/><path d="M24 12 V50" {s} stroke-width="6"/><path d="M40 12 V42 Q40 50 48 48" fill="none" {s} stroke-width="6"/>',
        "gear": f'<circle cx="30" cy="30" r="16" fill="{fill}" {s}/><circle cx="30" cy="30" r="6" fill="#111"/>'
                + "".join(f'<rect x="26" y="4" width="8" height="10" rx="2" fill="#111" transform="rotate({a} 30 30)"/>' for a in range(0, 360, 45)),
        "book": f'<path d="M30 14 Q18 8 6 12 V50 Q18 46 30 52 Q42 46 54 50 V12 Q42 8 30 14 Z" fill="{fill}" {s}/><path d="M30 14 V52" {s}/>'
                '<path d="M12 22 Q18 20 24 23M12 32 Q18 30 24 33M36 23 Q42 20 48 22M36 33 Q42 30 48 32" stroke="#111" stroke-width="2.5" fill="none"/>',
        "palette": f'<path d="M30 6 C14 6 4 18 6 32 C8 46 22 54 30 50 C36 47 30 40 36 38 C44 36 56 40 55 28 C54 14 44 6 30 6 Z" fill="{fill}" {s}/>'
                   f'<circle cx="20" cy="22" r="4" fill="{CORAL}"/><circle cx="32" cy="16" r="4" fill="#3D6FD1"/><circle cx="44" cy="24" r="4" fill="#FFD23F"/><circle cx="18" cy="36" r="4" fill="#7ED6B0"/>',
        "brain": f'<path d="M30 10 C22 4 10 8 10 18 C4 22 4 32 10 36 C10 46 20 52 30 48 C40 52 50 46 50 36 C56 32 56 22 50 18 C50 8 38 4 30 10 Z" fill="{fill}" {s}/>'
                 '<path d="M30 10 V48M20 20 Q26 24 22 30M40 20 Q34 24 38 30M18 38 Q24 36 26 42M42 38 Q36 36 34 42" stroke="#111" stroke-width="3" fill="none"/>',
        "chart": f'<path d="M8 52 H54" {s}/><rect x="12" y="34" width="9" height="18" fill="{fill}" {s}/><rect x="26" y="24" width="9" height="28" fill="{fill}" {s}/>'
                 f'<rect x="40" y="12" width="9" height="40" fill="{CORAL}" {s}/><path d="M10 26 L26 14 L36 20 L52 6" fill="none" {s}/>',
        "leaf": f'<path d="M10 50 C10 20 30 8 54 6 C54 32 40 50 10 50 Z" fill="{fill}" {s}/><path d="M10 50 L40 20" {s}/>',
        "flask": f'<path d="M24 6 V22 L10 50 Q8 56 14 56 H46 Q52 56 50 50 L36 22 V6 Z" fill="{fill}" {s}/><path d="M18 40 H42" {s}/><path d="M20 6 H40" {s}/>',
    }
    return E[kind]


# ---------------- mascots ----------------
def _face(wink, cx=100, ey=118, my=138):
    eyes = f'<circle cx="{cx-16}" cy="{ey}" r="7" fill="#111"/>'
    eyes += (f'<path d="M{cx+8} {ey+1} Q{cx+18} {ey-8} {cx+28} {ey+1}" fill="none" stroke="#111" stroke-width="6" stroke-linecap="round"/>' if wink
             else f'<circle cx="{cx+16}" cy="{ey}" r="7" fill="#111"/>')
    return (eyes + f'<path d="M{cx-14} {my} Q{cx} {my+14} {cx+14} {my}" fill="none" stroke="#111" stroke-width="6" stroke-linecap="round"/>'
            f'<ellipse cx="{cx-30}" cy="{my-2}" rx="8" ry="5" fill="{CORAL}" opacity=".55"/><ellipse cx="{cx+30}" cy="{my-2}" rx="8" ry="5" fill="{CORAL}" opacity=".55"/>')


def _cap(y=6):
    return (f'<rect x="72" y="{y+24}" width="56" height="22" rx="4" fill="#111"/>'
            f'<path d="M100 {y} L178 {y+24} L100 {y+48} L22 {y+24} Z" fill="#111"/>'
            f'<path d="M100 {y+24} L162 {y+32} L162 {y+64}" fill="none" stroke="#111" stroke-width="4"/><circle cx="162" cy="{y+68}" r="6" fill="#111"/>')


def _arms(wave):
    if wave:
        return ('<path d="M42 160 Q20 140 16 104" fill="none" stroke="#111" stroke-width="7" stroke-linecap="round"/>'
                '<circle cx="16" cy="96" r="11" fill="#fff" stroke="#111" stroke-width="6"/>'
                '<path d="M0 84 Q-6 96 0 108" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round"/>'
                '<path d="M32 82 Q38 92 34 104" fill="none" stroke="#111" stroke-width="4" stroke-linecap="round"/>'
                '<path d="M158 170 Q178 182 184 204" fill="none" stroke="#111" stroke-width="7" stroke-linecap="round"/>')
    return ('<path d="M42 170 Q22 182 16 204" fill="none" stroke="#111" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M158 170 Q178 182 184 204" fill="none" stroke="#111" stroke-width="7" stroke-linecap="round"/>')


def mascot(kind, accent, size=220, wink=False, wave=False, body="#ffffff"):
    """kind 'flask' = the chemistry flask; any emblem key = round buddy holding that emblem on its belly."""
    w, h = size, int(size * 1.2)
    if kind == "flask":
        liquid = "#ffffff" if body != "#ffffff" or wave else accent
        inner = f'''<path d="M80 58 L80 104 L32 200 Q24 224 50 224 L150 224 Q176 224 168 200 L120 104 L120 58 Z" fill="{body}" stroke="#111" stroke-width="7" stroke-linejoin="round"/>
<path d="M52 176 L148 176 L162 204 Q168 218 150 218 L50 218 Q32 218 38 204 Z" fill="{accent if not wave else '#fff'}"/>
<path d="M80 58 L80 104 L32 200 Q24 224 50 224 L150 224 Q176 224 168 200 L120 104 L120 58 Z" fill="none" stroke="#111" stroke-width="7" stroke-linejoin="round"/>
<circle cx="78" cy="196" r="6" fill="#fff" stroke="#111" stroke-width="3"/><circle cx="118" cy="190" r="4" fill="#fff" stroke="#111" stroke-width="3"/>
<rect x="70" y="52" width="60" height="12" rx="6" fill="#fff" stroke="#111" stroke-width="6"/>
{_cap(6)}{_face(wink, 100, 138, 156)}{_arms(wave) if wave else '<path d="M158 176 Q178 186 184 206" fill="none" stroke="#111" stroke-width="7" stroke-linecap="round"/>'}'''
    else:
        inner = f'''<rect x="38" y="62" width="124" height="164" rx="58" fill="{body}" stroke="#111" stroke-width="7"/>
<g transform="translate(70 152)"><rect x="-6" y="-6" width="72" height="72" rx="18" fill="{accent}" stroke="#111" stroke-width="5"/><g transform="translate(0 0)">{emblem(kind, '#fff')}</g></g>
{_cap(14)}{_face(wink, 100, 108, 126)}{_arms(wave)}'''
    return f'<svg width="{w}" height="{h}" viewBox="-10 0 210 240" aria-hidden="true" style="display:block;overflow:visible">{inner}</svg>'


def doodle(kind, accent):
    return (f'<svg width="140" height="140" viewBox="-6 -6 72 72" aria-hidden="true" style="display:block">'
            f'<circle cx="30" cy="30" r="34" fill="{accent}" stroke="#111" stroke-width="3"/>{emblem(kind, "#fff")}</svg>')


# ---------------- flags ----------------
_TRI_H = {"DE": ("#111", "#DD0000", "#FFCE00"), "NL": ("#AE1C28", "#fff", "#21468B"), "AT": ("#C8102E", "#fff", "#C8102E"),
          "LU": ("#EF3340", "#fff", "#00A3E0"), "EE": ("#0072CE", "#111", "#fff"), "HU": ("#CE2939", "#fff", "#477050"),
          "LT": ("#FDB913", "#006A44", "#C1272D"), "BG": ("#fff", "#00966E", "#D62612"), "RU": ("#fff", "#0039A6", "#D52B1E")}
_TRI_V = {"BE": ("#111", "#FDDA24", "#EF3340"), "FR": ("#002395", "#fff", "#ED2939"), "IT": ("#009246", "#fff", "#CE2B37"),
          "IE": ("#169B62", "#fff", "#FF883E"), "RO": ("#002B7F", "#FCD116", "#CE1126")}
_NORDIC = {"SE": ("#006AA7", "#FECC00", None), "DK": ("#C8102E", "#fff", None), "FI": ("#fff", "#003580", None),
           "NO": ("#BA0C2F", "#fff", "#00205B"), "IS": ("#02529C", "#fff", "#DC1E35")}
COUNTRY_NAMES = {"DE": "Germany", "NL": "Netherlands", "AT": "Austria", "LU": "Luxembourg", "EE": "Estonia", "HU": "Hungary",
                 "LT": "Lithuania", "BG": "Bulgaria", "BE": "Belgium", "FR": "France", "IT": "Italy", "IE": "Ireland", "RO": "Romania",
                 "SE": "Sweden", "DK": "Denmark", "FI": "Finland", "NO": "Norway", "IS": "Iceland", "UK": "United Kingdom",
                 "CH": "Switzerland", "ES": "Spain", "PT": "Portugal", "PL": "Poland", "CZ": "Czechia", "US": "USA", "CA": "Canada",
                 "JP": "Japan", "AU": "Australia", "SG": "Singapore", "GR": "Greece", "SI": "Slovenia", "HR": "Croatia", "CY": "Cyprus"}


def flag(code, w=54, h=36, uid="0"):
    cid = f"f{code}{uid}"
    if code in _TRI_H:
        a, b, c = _TRI_H[code]
        inner = f'<rect width="{w}" height="{h/3}" fill="{a}"/><rect y="{h/3}" width="{w}" height="{h/3}" fill="{b}"/><rect y="{2*h/3}" width="{w}" height="{h/3}" fill="{c}"/>'
    elif code in _TRI_V:
        a, b, c = _TRI_V[code]
        inner = f'<rect width="{w/3}" height="{h}" fill="{a}"/><rect x="{w/3}" width="{w/3}" height="{h}" fill="{b}"/><rect x="{2*w/3}" width="{w/3}" height="{h}" fill="{c}"/>'
    elif code in _NORDIC:
        bg, cr, inner_c = _NORDIC[code]
        inner = f'<rect width="{w}" height="{h}" fill="{bg}"/><rect x="{w*0.28}" width="{w*0.18}" height="{h}" fill="{cr}"/><rect y="{h*0.40}" width="{w}" height="{h*0.22}" fill="{cr}"/>'
        if inner_c:
            inner += f'<rect x="{w*0.33}" width="{w*0.08}" height="{h}" fill="{inner_c}"/><rect y="{h*0.46}" width="{w}" height="{h*0.10}" fill="{inner_c}"/>'
    elif code == "UK":
        inner = (f'<rect width="{w}" height="{h}" fill="#012169"/><path d="M0 0 L{w} {h} M{w} 0 L0 {h}" stroke="#fff" stroke-width="7"/>'
                 f'<path d="M0 0 L{w} {h} M{w} 0 L0 {h}" stroke="#C8102E" stroke-width="2.5"/><path d="M{w/2} 0 V{h} M0 {h/2} H{w}" stroke="#fff" stroke-width="10"/>'
                 f'<path d="M{w/2} 0 V{h} M0 {h/2} H{w}" stroke="#C8102E" stroke-width="5.5"/>')
    elif code == "CH":
        inner = f'<rect width="{w}" height="{h}" fill="#DA291C"/><rect x="{w/2-4}" y="{h/2-12}" width="8" height="24" fill="#fff"/><rect x="{w/2-12}" y="{h/2-4}" width="24" height="8" fill="#fff"/>'
    elif code == "ES":
        inner = f'<rect width="{w}" height="{h}" fill="#AA151B"/><rect y="{h/4}" width="{w}" height="{h/2}" fill="#F1BF00"/>'
    elif code == "PT":
        inner = f'<rect width="{w}" height="{h}" fill="#DA291C"/><rect width="{w*0.4}" height="{h}" fill="#046A38"/><circle cx="{w*0.4}" cy="{h/2}" r="6" fill="#FFE900" stroke="#111" stroke-width="1"/>'
    elif code == "PL":
        inner = f'<rect width="{w}" height="{h/2}" fill="#fff"/><rect y="{h/2}" width="{w}" height="{h/2}" fill="#DC143C"/>'
    elif code == "CZ":
        inner = f'<rect width="{w}" height="{h/2}" fill="#fff"/><rect y="{h/2}" width="{w}" height="{h/2}" fill="#D7141A"/><path d="M0 0 L{w*0.5} {h/2} L0 {h} Z" fill="#11457E"/>'
    elif code == "US":
        inner = f'<rect width="{w}" height="{h}" fill="#fff"/>' + "".join(f'<rect y="{i*h/7}" width="{w}" height="{h/14}" fill="#B22234"/>' for i in range(7)) + f'<rect width="{w*0.42}" height="{h*0.54}" fill="#3C3B6E"/>'
    elif code == "CA":
        inner = f'<rect width="{w}" height="{h}" fill="#fff"/><rect width="{w/4}" height="{h}" fill="#D52B1E"/><rect x="{3*w/4}" width="{w/4}" height="{h}" fill="#D52B1E"/><path d="M{w/2} {h*0.2} L{w*0.6} {h*0.5} L{w*0.54} {h*0.5} L{w*0.54} {h*0.78} L{w*0.46} {h*0.78} L{w*0.46} {h*0.5} L{w*0.4} {h*0.5} Z" fill="#D52B1E"/>'
    elif code == "JP":
        inner = f'<rect width="{w}" height="{h}" fill="#fff"/><circle cx="{w/2}" cy="{h/2}" r="{h*0.3}" fill="#BC002D"/>'
    elif code == "GR":
        inner = f'<rect width="{w}" height="{h}" fill="#0D5EAF"/>' + "".join(f'<rect y="{(2*i+1)*h/9}" width="{w}" height="{h/9}" fill="#fff"/>' for i in range(4)) + f'<rect width="{w*0.37}" height="{h*5/9}" fill="#0D5EAF"/><rect x="{w*0.15}" width="{w*0.07}" height="{h*5/9}" fill="#fff"/><rect y="{h*2/9}" width="{w*0.37}" height="{h/9}" fill="#fff"/>'
    else:
        inner = f'<rect width="{w}" height="{h}" fill="#EEE"/><text x="{w/2}" y="{h/2+6}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="16" fill="#111">{code}</text>'
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true" style="display:block;flex:none"><defs><clipPath id="{cid}">'
            f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="5"/></clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'
            f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="5" fill="none" stroke="#111" stroke-width="3"/></svg>')


# ---------------- icons ----------------
def icon(name, s=26, stroke="#111"):
    p = {
        "wallet": '<path d="M3 7h15a3 3 0 0 1 3 3v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M3 7l12-4 2 4"/><circle cx="16.5" cy="13.5" r="1.5"/>',
        "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
        "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><path d="M9 12h6M9 16h6"/>',
        "pen": '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
        "bookmark": '<path d="M6 3h12v18l-6-4-6 4z"/>',
        "send": '<path d="M21 3L3 11l7 3 3 7z"/><path d="M10 14l11-11"/>',
        "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
    }[name]
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{stroke}" stroke-width="2.2" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true" style="display:block;flex:none">{p}</svg>')
