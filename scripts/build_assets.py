#!/usr/bin/env python3
"""Build the profile README graphics (light and dark) into assets/.

Every number on these images is taken from a public repository or the portfolio's
data files; keep it that way when editing. Run: python3 scripts/build_assets.py
"""
from __future__ import annotations

import pathlib
from xml.sax.saxutils import escape

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": dict(bg="#f7f6f2", surface="#fcfbf8", ink="#202622", ink2="#47504b", ink3="#5c655f",
                  line="#dcd8cd", accent="#174b3b", sage="#a9c5b5", sage_soft="#dde9e1",
                  sand="#d9c9b4", sand_soft="#efe6d9"),
    "dark": dict(bg="#121614", surface="#171c19", ink="#ebe8e0", ink2="#bcc2bd", ink3="#9da59f",
                 line="#2a312d", accent="#8fc3ab", sage="#4b6a5b", sage_soft="#1d2c25",
                 sand="#6b5d4b", sand_soft="#2a251e"),
}

SERIF = "Newsreader, 'Iowan Old Style', Georgia, 'Times New Roman', serif"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

MOTION = """
  @media (prefers-reduced-motion: reduce) { * { animation: none !important; } .draw { stroke-dashoffset: 0 !important; } .fade { opacity: 1 !important; } }
"""


def text_width(s: str, size: float, k: float = 0.56) -> float:
    """Rough advance width; generous so wrapped lines never overflow."""
    return len(s) * size * k


def wrap(s: str, size: float, width: float, k: float = 0.56) -> list[str]:
    lines, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if text_width(trial, size, k) > width and cur:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def svg(w: int, h: int, body: str, title: str, css: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(title)}">\n<title>{escape(title)}</title>\n'
        f"<style>{css}{MOTION}</style>\n{body}\n</svg>\n"
    )


# ---------------------------------------------------------------- header

DISCIPLINES = [  # label, angle in degrees around the centre
    ("AI & ML", -90), ("Data science", -30), ("Software", 30),
    ("Research", 90), ("Writing", 150), ("Markets", 210),
]


def header(t: dict) -> str:
    import math

    w, h = 1200, 400
    cx, cy, r = 940, 200, 128
    parts = [
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="{t["surface"]}" stroke="{t["line"]}" stroke-width="2"/>',
        # left column
        f'<text x="64" y="92" font-family="{MONO}" font-size="15" letter-spacing="2.4" fill="{t["accent"]}" font-weight="600">AI/ML ENGINEER · DATA SCIENTIST · SOFTWARE ENGINEER</text>',
        f'<text x="60" y="178" font-family="{SERIF}" font-size="84" fill="{t["ink"]}">Sunil Dhakad</text>',
        f'<text x="64" y="236" font-family="{SERIF}" font-size="31" fill="{t["ink2"]}">Curiosity has many disciplines.</text>',
        f'<text x="64" y="276" font-family="{SERIF}" font-size="31" fill="{t["accent"]}">Mine meet in intelligence.</text>',
        f'<line x1="64" y1="314" x2="660" y2="314" stroke="{t["line"]}" stroke-width="1.5"/>',
        f'<text x="64" y="348" font-family="{SANS}" font-size="17" fill="{t["ink3"]}">B.Tech, AI &amp; Data Science · MITS-DU Gwalior · Reliance Foundation Scholar</text>',
    ]
    # constellation
    nodes = []
    for i, (label, deg) in enumerate(DISCIPLINES):
        a = math.radians(deg)
        nodes.append((label, cx + r * math.cos(a), cy + r * math.sin(a), i))
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["line"]}" stroke-width="1.5" stroke-dasharray="3 7"/>')
    for label, x, y, i in nodes:
        # curved thread from each discipline to the centre
        mx, my = (x + cx) / 2 + (y - cy) * 0.22, (y + cy) / 2 - (x - cx) * 0.22
        parts.append(
            f'<path class="draw" d="M{x:.1f},{y:.1f} Q{mx:.1f},{my:.1f} {cx},{cy}" fill="none" stroke="{t["accent"]}" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-dasharray="220" stroke-dashoffset="220" '
            f'style="animation: draw 1.4s {0.25 + i*0.18:.2f}s ease-out forwards"/>'
        )
    for label, x, y, i in nodes:
        anchor = "middle"
        lx, ly = x, y + 5
        if abs(x - cx) > 40:
            anchor = "start" if x > cx else "end"
            lx = x + (16 if x > cx else -16)
        else:
            ly = y - 18 if y < cy else y + 28
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{t["surface"]}" stroke="{t["accent"]}" stroke-width="2"/>')
        parts.append(
            f'<text class="fade" x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" font-family="{SANS}" font-size="15" '
            f'fill="{t["ink2"]}" opacity="0" style="animation: fade .6s {0.6 + i*0.18:.2f}s ease-out forwards">{escape(label)}</text>'
        )
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="30" fill="{t["sage_soft"]}" stroke="{t["accent"]}" stroke-width="2"/>')
    parts.append(f'<circle class="pulse" cx="{cx}" cy="{cy}" r="30" fill="none" stroke="{t["accent"]}" stroke-width="1.5"/>')
    parts.append(f'<text x="{cx}" y="{cy+7}" text-anchor="middle" font-family="{SERIF}" font-size="21" fill="{t["accent"]}">SD</text>')
    css = (
        "@keyframes draw { to { stroke-dashoffset: 0; } } @keyframes fade { to { opacity: 1; } }"
        "@keyframes pulse { 0% { r: 30px; opacity: .7; } 100% { r: 54px; opacity: 0; } }"
        ".pulse { animation: pulse 3.2s 2.4s ease-out infinite; opacity: 0; }"
    )
    return svg(w, h, "\n".join(parts),
               "Sunil Dhakad — AI/ML Engineer, Data Scientist, Software Engineer. Curiosity has many disciplines; mine meet in intelligence.",
               css)


# ---------------------------------------------------------------- at a glance

GLANCE = [
    ("2", "IEEE papers", "published · 2026"),
    ("2", "works accepted", "ICADCML · CRC Press"),
    ("9", "featured projects", "AI · data · software · 3D"),
    ("6", "live demos", "open in the browser"),
]


def glance(t: dict) -> str:
    w, h = 1200, 150
    cell = w / len(GLANCE)
    parts = [f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{t["surface"]}" stroke="{t["line"]}" stroke-width="2"/>']
    for i, (num, label, sub) in enumerate(GLANCE):
        x = i * cell + 40
        if i:
            parts.append(f'<line x1="{i*cell:.0f}" y1="30" x2="{i*cell:.0f}" y2="{h-30}" stroke="{t["line"]}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x:.0f}" y="86" font-family="{SERIF}" font-size="64" fill="{t["accent"]}">{num}</text>')
        parts.append(f'<text x="{x+54:.0f}" y="68" font-family="{SANS}" font-size="20" font-weight="600" fill="{t["ink"]}">{escape(label)}</text>')
        parts.append(f'<text x="{x+54:.0f}" y="94" font-family="{SANS}" font-size="15.5" fill="{t["ink3"]}">{escape(sub)}</text>')
    return svg(w, h, "\n".join(parts), "At a glance: 2 IEEE papers published, 2 works accepted, 9 featured projects, 6 live demos.")


# ---------------------------------------------------------------- project cards

PROJECTS = [
    dict(id="seva-setu", domain="AGENTIC AI · MCP · EVALUATION", title="Seva Setu, agent-ready",
         line="AI assistants that help a citizen apply for a pension through MCP — without ever becoming the system of record.",
         metric="31 / 31 persona scenarios · 159 / 159 DB checks", status="LIVE",
         chips=["Python", "Flask", "MCP", "OAuth", "PostgreSQL", "Docker"]),
    dict(id="pharmatrix", domain="GRAPH NEURAL NETWORKS · DRUG DISCOVERY", title="PharMatrix",
         line="Drug-drug interaction prediction over a biomedical knowledge graph, with the trained model running entirely in the browser.",
         metric="AUROC 0.9621 vs 0.9343 best baseline", status="LIVE",
         chips=["PyTorch", "R-GCN", "ONNX Web", "RDKit", "React"]),
    dict(id="medivault", domain="HEALTHCARE AI · RETRIEVAL · SECURITY", title="MediVault",
         line="Patient-controlled health records with AI-Vaidya, a consent-aware clinical retrieval assistant.",
         metric="12 / 13 lab-validation items met · synthetic data", status="PROTOTYPE",
         chips=["Express 5", "Next.js 15", "PostgreSQL RLS", "RAG"]),
    dict(id="sentinel", domain="MACHINE LEARNING · FRAUD · DRIFT", title="SentiNel",
         line="Fraud detection that adapts when fraud patterns change: online learning, drift detection on delayed labels, gated retraining.",
         metric="PR-AUC 0.434 vs 0.093 frozen, after sudden drift", status="LIVE · SIMULATED",
         chips=["Python", "XGBoost", "River", "FastAPI", "React", "Pyodide"]),
    dict(id="episense", domain="TIME SERIES · PUBLIC HEALTH", title="EpiSense",
         line="Monthly dengue forecasts for Kerala's 14 districts, tested walk-forward on months the model never saw.",
         metric="24% lower RMSE than baseline · 336 forecasts", status="LIVE",
         chips=["Python", "XGBoost", "pandas", "Streamlit"]),
    dict(id="image-captioning", domain="DEEP LEARNING · VISION + LANGUAGE", title="Image captioning",
         line="A DenseNet201 encoder and bidirectional LSTM decoder that describe a photograph in one sentence.",
         metric="Best validation loss 3.27 · greedy and beam search", status="TRAINED MODEL",
         chips=["PyTorch", "CUDA", "DenseNet201", "BiLSTM", "Streamlit"]),
    dict(id="dhakad-trading", domain="QUANT FINANCE · OPTIONS ANALYTICS", title="Dhakad Pro Trading",
         line="Options analytics for NSE/BSE that reports only out-of-sample, cost-adjusted backtests.",
         metric="No returns claimed · live orders off by default", status="ANALYSIS TOOL",
         chips=["Python", "FastAPI", "SQLite", "Walk-forward tests"]),
    dict(id="somato3d", domain="3D GRAPHICS · HEALTH EDUCATION", title="Somato3D",
         line="A browser-based 3D anatomy atlas with layer toggles, cross-section slicing and exercise-to-muscle mapping.",
         metric="2,500+ structures · 876 exercises mapped", status="LIVE",
         chips=["Three.js", "WebGL 2", "JavaScript", "Vite"]),
    dict(id="stockgyan", domain="FINANCIAL DATA · INTERFACE", title="StockGyan",
         line="A React dashboard for stock trends and multi-horizon forecast views, built as an interface prototype.",
         metric="Prototype · prices and forecasts simulated", status="LIVE · DEMO DATA",
         chips=["React", "TypeScript", "Tailwind CSS", "Vite"]),
]


def chip_row(t: dict, chips: list[str], x: float, y: float, max_x: float, fs: float = 15) -> list[str]:
    out = []
    for c in chips:
        cw = text_width(c, fs, 0.53) + 24
        if x + cw > max_x:
            print(f"warning: chip {c!r} does not fit and was left out")
            break
        out.append(f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="30" rx="15" fill="none" stroke="{t["line"]}" stroke-width="1.5"/>')
        out.append(f'<text x="{x + cw/2:.1f}" y="{y+20}" text-anchor="middle" font-family="{SANS}" font-size="{fs}" fill="{t["ink2"]}">{escape(c)}</text>')
        x += cw + 8
    return out


def card(t: dict, p: dict) -> str:
    w, h, pad = 540, 310, 30
    parts = [
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{t["surface"]}" stroke="{t["line"]}" stroke-width="2"/>',
        f'<rect x="1" y="30" width="5" height="64" rx="2.5" fill="{t["accent"]}"/>',
        f'<text x="{pad}" y="52" font-family="{MONO}" font-size="13" letter-spacing="1.2" font-weight="600" fill="{t["accent"]}">{escape(p["domain"])}</text>',
    ]
    live = p["status"].startswith("LIVE")
    sw = len(p["status"]) * (12 * 0.62 + 1) + 24 + (14 if live else 0)  # mono advance + letter-spacing
    parts.append(f'<rect x="{w-pad-sw:.1f}" y="34" width="{sw:.1f}" height="26" rx="13" fill="{t["sage_soft"] if live else t["sand_soft"]}"/>')
    if live:
        parts.append(f'<circle cx="{w-pad-sw+14:.1f}" cy="47" r="4" fill="{t["accent"]}"/>')
    parts.append(f'<text x="{w-pad-sw + (26 if live else 12):.1f}" y="51.5" font-family="{MONO}" font-size="12" letter-spacing="1" fill="{t["ink2"]}">{escape(p["status"])}</text>')
    parts.append(f'<text x="{pad}" y="104" font-family="{SERIF}" font-size="36" fill="{t["ink"]}">{escape(p["title"])}</text>')
    for j, ln in enumerate(wrap(p["line"], 18, w - 2 * pad, 0.5)[:3]):
        parts.append(f'<text x="{pad}" y="{140 + j*25}" font-family="{SANS}" font-size="18" fill="{t["ink2"]}">{escape(ln)}</text>')
    parts.append(f'<text x="{pad}" y="230" font-family="{SANS}" font-size="16" font-weight="600" fill="{t["accent"]}">◆  {escape(p["metric"])}</text>')
    parts += chip_row(t, p["chips"], pad, 252, w - pad)
    return svg(w, h, "\n".join(parts), f'{p["title"]}: {p["line"]} {p["metric"]}.')


# ---------------------------------------------------------------- toolkit

TOOLKIT = [
    ("Machine learning", ["XGBoost", "Online learning", "Drift detection", "Time series", "Walk-forward tests"]),
    ("Deep learning", ["PyTorch", "CUDA", "OpenCV", "NLP", "BLEU · recall@k · MRR"]),
    ("Retrieval & agents", ["RAG", "Hybrid retrieval", "Reranking", "Embeddings", "MCP servers", "Tool use"]),
    ("Data", ["PostgreSQL", "SQL", "Row-level security", "Prisma", "Valkey / Redis", "BI & analytics"]),
    ("Software", ["Python", "TypeScript", "Node.js", "FastAPI", "Flask", "React", "Next.js"]),
    ("Infrastructure", ["Docker", "GitHub Actions", "Caddy", "Prometheus", "Playwright", "k6"]),
]


def toolkit(t: dict) -> str:
    w, row_h, top = 1000, 60, 34
    h = top * 2 + row_h * len(TOOLKIT) - 18
    parts = [f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{t["surface"]}" stroke="{t["line"]}" stroke-width="2"/>']
    for i, (label, chips) in enumerate(TOOLKIT):
        y = top + i * row_h
        if i:
            parts.append(f'<line x1="40" y1="{y-15}" x2="{w-40}" y2="{y-15}" stroke="{t["line"]}" stroke-width="1"/>')
        parts.append(f'<text x="44" y="{y+20}" font-family="{MONO}" font-size="14" letter-spacing="1.2" font-weight="600" fill="{t["accent"]}">{escape(label.upper())}</text>')
        parts += chip_row(t, chips, 250, y, w - 36)
    return svg(w, h, "\n".join(parts), "Toolkit — " + "; ".join(f"{l}: {', '.join(c)}" for l, c in TOOLKIT))


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        (OUT / f"header-{name}.svg").write_text(header(t))
        (OUT / f"glance-{name}.svg").write_text(glance(t))
        (OUT / f"toolkit-{name}.svg").write_text(toolkit(t))
        for p in PROJECTS:
            (OUT / f"card-{p['id']}-{name}.svg").write_text(card(t, p))
    print("wrote", len(list(OUT.glob("*.svg"))), "files to", OUT)


if __name__ == "__main__":
    main()
