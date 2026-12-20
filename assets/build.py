#!/usr/bin/env python3
"""Generates the SVG assets for the profile README (dark + light variants).

Run:  python3 assets/build.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent

ACCENT = "#FF7A45"
THEMES = {
    "dark": dict(bg="#0A0A0B", panel="#111113", border="#232327", fg="#F4F4F5",
                 muted="#8B8B93", dim="#3A3A40", dot="#1C1C20", chip="#18181B"),
    "light": dict(bg="#FCFCFB", panel="#F4F4F2", border="#E4E4E0", fg="#0A0A0B",
                  muted="#6B6B73", dim="#C9C9C4", dot="#E9E9E5", chip="#F1F1EE"),
}
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
LANG = {"Python": "#3572A5", "Go": "#00ADD8", "TypeScript": "#3178C6",
        "JavaScript": "#F1E05A", "Rust": "#DEA584", "Lua": "#000080"}


def e(s):
    return escape(s)


# ───────────────────────────────── header ──────────────────────────────────
def header(t, name):
    W, H = 1200, 420
    c = THEMES[t]
    phrases = [
        "builds multi-agent systems with shared memory.",
        "writes Go from raw TCP sockets up.",
        "reverse-engineers APIs for fun and profit.",
        "ships products real people use.",
        "uses neovim, btw.",
    ]
    n, step = len(phrases), 3.2
    total = n * step
    typed = []
    for i, p in enumerate(phrases):
        a, b = i * step / total * 100, (i + 1) * step / total * 100
        typed.append(f"""
      @keyframes p{i} {{ 0%,{max(a-0.01,0):.2f}% {{opacity:0;transform:translateY(8px)}}
        {a+2:.2f}%,{b-3:.2f}% {{opacity:1;transform:translateY(0)}}
        {b-0.5:.2f}%,100% {{opacity:0;transform:translateY(-8px)}} }}
      .p{i} {{ animation: p{i} {total}s cubic-bezier(.2,.7,.2,1) infinite; opacity:0 }}""")
    lines = "\n".join(
        f'<text class="p{i} mono" x="96" y="262" font-size="22" fill="{c["fg"]}">{e(p)}</text>'
        for i, p in enumerate(phrases))

    # agent graph (nod to NodeMind)
    gx, gy = 930, 190
    nodes = {"pm": (gx-120, gy-95), "fe": (gx+125, gy-80), "be": (gx+150, gy+70),
             "qa": (gx-135, gy+80), "ops": (gx+10, gy+140), "core": (gx, gy)}
    edges = [("core", k) for k in nodes if k != "core"] + [("pm", "fe"), ("be", "ops"), ("qa", "pm")]
    edge_svg = []
    for i, (a, b) in enumerate(edges):
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        edge_svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c["dim"]}" stroke-width="1.2"/>')
        if a == "core":
            edge_svg.append(
                f'<line class="flow" style="animation-delay:-{i*0.45:.2f}s" x1="{x1}" y1="{y1}" '
                f'x2="{x2}" y2="{y2}" stroke="{ACCENT}" stroke-width="1.6" stroke-linecap="round"/>')
    node_svg = []
    for i, (k, (x, y)) in enumerate(nodes.items()):
        if k == "core":
            node_svg.append(f"""
      <circle cx="{x}" cy="{y}" r="34" fill="none" stroke="{ACCENT}" stroke-opacity=".35" class="ring"/>
      <circle cx="{x}" cy="{y}" r="22" fill="{c['bg']}" stroke="{ACCENT}" stroke-width="1.6"/>
      <circle cx="{x}" cy="{y}" r="5" fill="{ACCENT}"/>""")
        else:
            node_svg.append(f"""
      <g class="node" style="animation-delay:-{i*0.7:.1f}s">
        <circle cx="{x}" cy="{y}" r="15" fill="{c['panel']}" stroke="{c['muted']}" stroke-width="1.2"/>
        <text class="mono" x="{x}" y="{y+4}" font-size="11" text-anchor="middle" fill="{c['fg']}">{k}</text>
      </g>""")

    chips = ["SWE @ ANAKIN (YC W21)", "CSE @ VIT BHOPAL", "CODEFORCES PUPIL", "500+ PROBLEMS"]
    chip_svg, cx = [], 96
    for ch in chips:
        w = len(ch) * 8.6 + 28
        chip_svg.append(f'<rect x="{cx}" y="330" width="{w:.0f}" height="34" rx="17" fill="{c["chip"]}" stroke="{c["border"]}"/>'
                        f'<text class="mono" x="{cx + w/2:.0f}" y="352" font-size="13" letter-spacing=".6" text-anchor="middle" fill="{c["muted"]}">{e(ch)}</text>')
        cx += w + 10

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Ansh Lachhwani">
  <defs>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.3" fill="{c['dot']}"/></pattern>
    <radialGradient id="glow" cx="78%" cy="45%" r="45%">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity="{'.16' if t=='dark' else '.10'}"/>
      <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="fade" x1="0" x2="1"><stop offset=".35" stop-color="{c['bg']}"/><stop offset="1" stop-color="{c['bg']}" stop-opacity="0"/></linearGradient>
    <clipPath id="r"><rect width="{W}" height="{H}" rx="20"/></clipPath>
    <style>
      .sans {{ font-family: {SANS} }}
      .mono {{ font-family: {MONO} }}
      .caret {{ animation: blink 1.05s steps(1) infinite }}
      @keyframes blink {{ 50% {{ opacity: 0 }} }}
      .flow {{ stroke-dasharray: 14 400; animation: flow 3.2s linear infinite }}
      @keyframes flow {{ from {{ stroke-dashoffset: 0 }} to {{ stroke-dashoffset: -414 }} }}
      .ring {{ transform-origin: {gx}px {gy}px; animation: ring 2.8s ease-out infinite }}
      @keyframes ring {{ 0% {{ transform: scale(.7); opacity: .9 }} 100% {{ transform: scale(1.9); opacity: 0 }} }}
      .node {{ animation: bob 5s ease-in-out infinite }}
      @keyframes bob {{ 50% {{ transform: translateY(-5px) }} }}
      .live {{ animation: live 2s ease-in-out infinite }}
      @keyframes live {{ 50% {{ opacity: .25 }} }}
      {''.join(typed)}
    </style>
  </defs>
  <g clip-path="url(#r)">
    <rect width="{W}" height="{H}" fill="{c['bg']}"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <rect width="{W}" height="{H}" fill="url(#glow)"/>
    <g>{''.join(edge_svg)}{''.join(node_svg)}</g>
    <rect width="720" height="{H}" fill="url(#fade)"/>

    <circle class="live" cx="102" cy="78" r="5" fill="{ACCENT}"/>
    <text class="mono" x="118" y="83" font-size="15" fill="{c['muted']}">ansh@anakin <tspan fill="{c['dim']}">~</tspan> <tspan fill="{ACCENT}">$</tspan> whoami</text>

    <text class="sans" x="92" y="180" font-size="84" font-weight="700" letter-spacing="-3.5" fill="{c['fg']}">Ansh Lachhwani<tspan fill="{ACCENT}">.</tspan></text>

    <text class="mono" x="72" y="262" font-size="22" fill="{ACCENT}">→</text>
    {lines}
    <rect class="caret" x="96" y="276" width="12" height="3" fill="{ACCENT}"/>

    {''.join(chip_svg)}
    <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="19.5" fill="none" stroke="{c['border']}"/>
  </g>
</svg>
"""
    (OUT / f"header-{t}.svg").write_text(svg)


# ───────────────────────────────── cards ───────────────────────────────────
PROJECTS = [
    dict(slug="nodemind", idx="01", cat="AGENT INFRA", name="NodeMind", lang="Python",
         desc=["Graph memory for multi-agent swarms. Agents write", "atomic notes to a shared semantic knowledge graph."],
         stack=["ChromaDB", "MongoDB", "WebSockets", "React Flow"], metric="−40% tokens"),
    dict(slug="gummybear-ai", idx="02", cat="DEV TOOLS", name="gummybear-ai", lang="Go",
         desc=["Terminal-native AI coding harness. Concurrent Go", "orchestrator + Lua client for inline Neovim diffs."],
         stack=["Go", "Lua", "Neovim", "Agents"], metric="self-verifying"),
    dict(slug="campus-connect", idx="03", cat="REAL-TIME", name="Campus Connect", lang="JavaScript",
         desc=["Anonymous campus video chat. WebRTC through a", "custom coTURN relay on EC2 to punch campus NATs."],
         stack=["Next.js", "WebRTC", "Socket.io", "AWS EC2"], metric="1k+ calls day 1"),
    dict(slug="auto-clipper", idx="04", cat="MEDIA / ML", name="Auto-Clipper", lang="Python",
         desc=["Twitch / YouTube link in, ranked + captioned 9:16", "shorts out. Fully local. Zero LLMs, zero cloud."],
         stack=["Whisper", "FFmpeg", "HLS", "Apple Silicon"], metric="100% local"),
    dict(slug="bigbearlifts", idx="05", cat="PRODUCT", name="BigBearLifts", lang="TypeScript",
         desc=["Self-hostable, offline-first strength log. Set-by-set", "logging, PRs, tonnage charts, syncs to your Postgres."],
         stack=["Next.js", "PWA", "Postgres", "Offline"], metric="self-hosted"),
    dict(slug="rag", idx="06", cat="RETRIEVAL", name="RAG Search Pipeline", lang="Python",
         desc=["RAG engine from first principles: inverted index", "→ BM25 → semantic vectors → LLM generation."],
         stack=["BM25", "Embeddings", "Vector Search", "LLMs"], metric="from scratch"),
]


def card(t, p):
    W, H = 600, 280
    c = THEMES[t]
    lc = LANG[p["lang"]]
    desc = "".join(
        f'<text class="sans" x="32" y="{142 + i*27}" font-size="18" fill="{c["muted"]}">{e(l)}</text>'
        for i, l in enumerate(p["desc"]))
    chips, x = [], 32
    for s in p["stack"]:
        w = len(s) * 8.2 + 24
        chips.append(f'<rect x="{x}" y="216" width="{w:.0f}" height="30" rx="8" fill="{c["chip"]}" stroke="{c["border"]}"/>'
                     f'<text class="mono" x="{x + w/2:.0f}" y="236" font-size="13" text-anchor="middle" fill="{c["fg"]}">{e(s)}</text>')
        x += w + 8
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(p['name'])}">
  <defs>
    <style>.sans{{font-family:{SANS}}}.mono{{font-family:{MONO}}}
      .sweep{{animation:sweep 6s ease-in-out infinite}}
      @keyframes sweep{{0%,100%{{opacity:.0}}50%{{opacity:1}}}}</style>
    <linearGradient id="top" x1="0" x2="1"><stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/><stop offset=".5" stop-color="{ACCENT}"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></linearGradient>
  </defs>
  <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{c['panel'] if t=='dark' else c['bg']}" stroke="{c['border']}"/>
  <rect class="sweep" x="60" y="0" width="{W-120}" height="1.5" fill="url(#top)"/>
  <text class="mono" x="32" y="48" font-size="13" letter-spacing="1.4" fill="{c['muted']}"><tspan fill="{ACCENT}">{p['idx']}</tspan>  /  {e(p['cat'])}</text>
  <circle cx="{W - 32 - len(p['lang'])*7.8 - 14:.0f}" cy="44" r="5" fill="{lc}"/>
  <text class="mono" x="{W-32}" y="49" font-size="13" text-anchor="end" fill="{c['muted']}">{p['lang']}</text>
  <text class="sans" x="30" y="100" font-size="32" font-weight="700" letter-spacing="-1" fill="{c['fg']}">{e(p['name'])}</text>
  <text class="mono" x="{W-32}" y="98" font-size="14" text-anchor="end" fill="{ACCENT}">{e(p['metric'])}</text>
  {desc}
  {''.join(chips)}
</svg>
"""
    (OUT / f"card-{p['slug']}-{t}.svg").write_text(svg)


# ───────────────────────────── section labels ──────────────────────────────
def label(t, slug, idx, text):
    c = THEMES[t]
    W, H = 1200, 64
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(text)}">
  <style>.m{{font-family:{MONO}}}</style>
  <text class="m" x="0" y="40" font-size="22" letter-spacing="3" fill="{c['muted']}"><tspan fill="{ACCENT}">{idx}</tspan>  —  {e(text.upper())}</text>
  <line x1="{(len(text)+7)*16.2 + 28:.0f}" y1="33" x2="{W}" y2="33" stroke="{c['border']}" stroke-width="1.5"/>
</svg>
"""
    (OUT / f"label-{slug}-{t}.svg").write_text(svg)


LABELS = [("now", "00", "Now"), ("work", "01", "Selected work"), ("scratch", "02", "Built from scratch"),
          ("stack", "03", "Stack"), ("activity", "04", "Activity")]

for t in THEMES:
    header(t, "Ansh Lachhwani")
    for p in PROJECTS:
        card(t, p)
    for slug, idx, text in LABELS:
        label(t, slug, idx, text)
print("ok")
