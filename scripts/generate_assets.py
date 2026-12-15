"""
Deterministic SVG Portfolio Asset Compiler for Gobind Patel (@GobindPatel2441).
Generates Dark ("Obsidian Cinema") and Light ("Alabaster Atelier") adaptive SVGs:
  - assets/hero.svg (+ hero-light.svg)
  - assets/about-bento.svg (+ about-bento-light.svg)
  - assets/project-illustrations/*.svg (+ *-light.svg)
  - assets/tech-ecosystem.svg (+ tech-ecosystem-light.svg)
  - assets/analytics-dashboard.svg (+ analytics-dashboard-light.svg)
  - assets/contribution/neural-heatmap.svg (+ neural-heatmap-light.svg)
  - assets/credentials-deck.svg (+ credentials-deck-light.svg)
  - assets/section-dividers/*.svg (+ *-light.svg)
  - assets/pills/*.svg (+ *-light.svg)
  - assets/footer.svg (+ footer-light.svg)
"""

from __future__ import annotations
from datetime import datetime
import json
from pathlib import Path
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRIPT_DIR.parent
ASSETS_DIR = ROOT_DIR / "assets"
sys.path.insert(0, str(SCRIPT_DIR))

from svg_theme import (
    DARK_THEME,
    LIGHT_THEME,
    ThemePalette,
    cinema_shell,
    common_defs,
    constellation_mesh,
    corner_brackets,
    esc,
    pill_tag,
    status_beacon,
    telemetry_ring,
    wrap_svg,
)


def wrap_words(text: str, max_chars: int) -> list[str]:
    """Word-boundary wrapper ensuring zero mid-word character splits."""
    words = text.split()
    lines: list[str] = []
    cur = ""
    for w in words:
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= max_chars:
            cur = f"{cur} {w}"
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def write_pair(rel_base: str, builder_fn) -> list[Path]:
    """Writes `<rel_base>.svg` (dark default) and `<rel_base>-light.svg` (light variant)."""
    out_dark = ASSETS_DIR / f"{rel_base}.svg"
    out_light = ASSETS_DIR / f"{rel_base}-light.svg"
    out_dark.parent.mkdir(parents=True, exist_ok=True)
    out_dark.write_text(builder_fn(DARK_THEME), encoding="utf-8")
    out_light.write_text(builder_fn(LIGHT_THEME), encoding="utf-8")
    return [out_dark, out_light]


# ============================================================================
# 4.1 — CINEMATIC ANIMATED HERO (1200 x 450)
# ============================================================================
def build_hero(t: ThemePalette) -> str:
    W, H = 1200, 450
    nodes = [
        (56, 62), (145, 48), (242, 86), (110, 148), (330, 58), (430, 92),
        (540, 54), (630, 96), (68, 285), (175, 320), (310, 298), (485, 315),
        (640, 290), (740, 62), (885, 52), (1040, 66), (1135, 105), (1140, 295),
    ]
    edges = [
        (0, 1), (1, 2), (0, 3), (2, 3), (2, 4), (4, 5), (5, 6), (6, 7),
        (8, 9), (9, 10), (10, 11), (11, 12), (3, 8), (7, 13), (13, 14),
        (14, 15), (15, 16), (16, 17),
    ]

    # Left hero copy + Right Live Neural Console + Bottom Divided KPI Strip
    kpis = [
        ("8.89 / 10", "B.TECH CSE (AI/ML) CGPA", "First Division w/ Distinction"),
        ("2ND PRIZE", "CHAKRAVYUH 1.0 NATIONAL", "36-Hour Collegiate Hackathon"),
        ("12 REPOS", "ORIGINAL AI & FULL-STACK", "7 Python AI & RAG Systems"),
        ("11+ INDIC", "MULTIMODAL EMOTION AI", "DeepFace · NLLB-200 · Llama 3"),
    ]
    kpi_svg = []
    strip_x, strip_y, strip_w, strip_h = 48, 350, 1104, 60
    kpi_svg.append(
        f'<rect x="{strip_x}" y="{strip_y}" width="{strip_w}" height="{strip_h}" rx="12" '
        f'fill="{t.tile_bg}" fill-opacity="0.88" stroke="{t.tile_stroke}" stroke-width="1" />'
    )
    col_w = strip_w / 4
    for idx, (val, lbl, sub) in enumerate(kpis):
        cx_i = strip_x + idx * col_w
        if idx > 0:
            kpi_svg.append(
                f'<line x1="{cx_i:.1f}" y1="{strip_y + 10}" x2="{cx_i:.1f}" y2="{strip_y + strip_h - 10}" '
                f'stroke="{t.divider_line}" stroke-width="1" />'
            )
        kpi_svg.append(
            f'<text x="{cx_i + 22:.1f}" y="{strip_y + 26}" class="f-mono" font-size="16" font-weight="800" fill="{t.gold_main}">{esc(val)}</text>'
            f'<text x="{cx_i + 22:.1f}" y="{strip_y + 41}" class="f-mono" font-size="9" font-weight="700" fill="{t.ink_main}" letter-spacing="0.08em">{esc(lbl)}</text>'
            f'<text x="{cx_i + 22:.1f}" y="{strip_y + 53}" class="f-sans" font-size="9.5" fill="{t.ink_muted}">{esc(sub)}</text>'
        )

    # Right-side macOS Live Neural Telemetry Console (x=690, y=94, w=462, h=236)
    tx, ty, tw, th = 690, 94, 462, 236
    terminal_svg = f"""
  <g>
    <rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="13" fill="{t.terminal_bg}" stroke="{t.tile_stroke}" stroke-width="1.2" />
    <path d="M {tx} {ty + 13} Q {tx} {ty} {tx + 13} {ty} H {tx + tw - 13} Q {tx + tw} {ty} {tx + tw} {ty + 13} V {ty + 32} H {tx} Z"
          fill="{t.terminal_bar}" />
    <line x1="{tx}" y1="{ty + 32}" x2="{tx + tw}" y2="{ty + 32}" stroke="{t.divider_line}" stroke-width="1" />
    <circle cx="{tx + 18}" cy="{ty + 16}" r="4.5" fill="#EF4444" />
    <circle cx="{tx + 33}" cy="{ty + 16}" r="4.5" fill="#EAB308" />
    <circle cx="{tx + 48}" cy="{ty + 16}" r="4.5" fill="#22C55E" />
    <text x="{tx + tw / 2:.1f}" y="{ty + 20}" text-anchor="middle" class="f-mono" font-size="10" font-weight="600" fill="{t.ink_muted}">gobind@neural-atelier — zsh</text>
    <text x="{tx + tw - 16}" y="{ty + 20}" text-anchor="end" class="f-mono" font-size="9" font-weight="700" fill="{t.emerald}">● LIVE</text>

    <text x="{tx + 18}" y="{ty + 56}" class="f-mono" font-size="11" fill="{t.gold_main}" font-weight="700">➜ ~</text>
    <text x="{tx + 48}" y="{ty + 56}" class="f-mono" font-size="11" fill="{t.ink_hi}">gobind --inspect-systems --verified</text>

    <text x="{tx + 18}" y="{ty + 80}" class="f-mono" font-size="10.2" fill="{t.emerald}">[SENTIX]</text>
    <text x="{tx + 82}" y="{ty + 80}" class="f-mono" font-size="10.2" fill="{t.ink_sec}">Multimodal Affect + ASL BiLSTM · 2.03ms CPU</text>

    <text x="{tx + 18}" y="{ty + 101}" class="f-mono" font-size="10.2" fill="{t.cyan}">[MED-RAG]</text>
    <text x="{tx + 82}" y="{ty + 101}" class="f-mono" font-size="10.2" fill="{t.ink_sec}">FAISS 384d (&lt;15ms) → Groq LPU (150+ tok/s)</text>

    <text x="{tx + 18}" y="{ty + 122}" class="f-mono" font-size="10.2" fill="{t.gold_main}">[LOCAL-AI]</text>
    <text x="{tx + 88}" y="{ty + 122}" class="f-mono" font-size="10.2" fill="{t.ink_sec}">FastAPI + ChromaDB + Ollama Zero-Key RAG</text>

    <text x="{tx + 18}" y="{ty + 143}" class="f-mono" font-size="10.2" fill="{t.amber}">[AWARD]</text>
    <text x="{tx + 82}" y="{ty + 143}" class="f-mono" font-size="10.2" fill="{t.ink_sec}">2nd Prize · Chakravyuh 1.0 National Sprint</text>

    <line x1="{tx + 18}" y1="{ty + 160}" x2="{tx + tw - 18}" y2="{ty + 160}" stroke="{t.divider_line}" stroke-dasharray="3 3" />

    <!-- Animated Neural Pipeline Mini-Trace inside Console -->
    <text x="{tx + 18}" y="{ty + 180}" class="f-mono" font-size="9.2" font-weight="700" fill="{t.ink_muted}" letter-spacing="0.08em">ACTIVE INFERENCE PIPELINE</text>
    <path id="hero-pipe" d="M {tx + 28} {ty + 202} H {tx + tw - 28}" stroke="{t.divider_line}" stroke-width="1.5" fill="none" />
    <circle r="3.2" fill="{t.emerald}" filter="url(#hero-soft-glow)">
      <animateMotion dur="3.4s" repeatCount="indefinite" path="M {tx + 28} {ty + 202} H {tx + tw - 28}" />
    </circle>
    {pill_tag(tx + 18, ty + 191, 88, 22, "Vision/NLP", t.tile_bg, t.tile_stroke, t.ink_main, 9.2)}
    {pill_tag(tx + 126, ty + 191, 96, 22, "FAISS/NLLB", t.tile_bg, t.gold_tint_stroke, t.gold_main, 9.2)}
    {pill_tag(tx + 242, ty + 191, 96, 22, "Llama3/Groq", t.tile_bg, t.emerald_tint_stroke, t.emerald, 9.2)}
    <text x="{tx + 354}" y="{ty + 206}" class="f-mono" font-size="10.5" font-weight="700" fill="{t.ink_hi}">READY</text>
    <rect x="{tx + 394}" y="{ty + 195}" width="7" height="13" rx="1.5" fill="{t.gold_main}" class="cursor-blink" />
  </g>"""

    body = f"""
  {common_defs(t, "hero")}
  {cinema_shell(W, H, t, "hero", pad=12, inner_pad=12, with_beam=True)}
  {constellation_mesh(nodes, edges, t.gold_main, t.is_dark)}
  {corner_brackets(38, 38, W - 76, H - 76, t.gold_main, size=12, opacity=0.45)}

  <!-- Top Capsule Bar -->
  <rect x="48" y="44" width="44" height="28" rx="8" fill="{t.gold_tint_bg}" stroke="{t.gold_tint_stroke}" stroke-width="1" />
  <text x="70" y="62" text-anchor="middle" class="f-mono" font-size="12" font-weight="800" fill="{t.gold_main}">GP.</text>

  <rect x="104" y="44" width="388" height="28" rx="14" fill="{t.emerald_tint_bg}" stroke="{t.emerald_tint_stroke}" stroke-width="1" />
  {status_beacon(122, 58, t.emerald)}
  <text x="136" y="62" class="f-mono" font-size="10" font-weight="700" fill="{t.emerald}" letter-spacing="0.09em">AVAILABLE FOR AI/ML &amp; SWE ROLES · CLASS OF 2027</text>

  <rect x="936" y="44" width="216" height="28" rx="14" fill="{t.tile_bg}" stroke="{t.tile_stroke}" stroke-width="1" />
  <text x="1044" y="62" text-anchor="middle" class="f-mono" font-size="10" font-weight="600" fill="{t.ink_sec}" letter-spacing="0.06em">BHUBANESWAR, IN · UTC+5:30</text>

  <!-- Left Monumental Display Identity -->
  <text x="48" y="106" class="f-mono" font-size="11" font-weight="700" fill="{t.gold_main}" letter-spacing="0.24em">GOBIND PATEL  //  @GOBINDPATEL2441</text>

  <text x="48" y="160" class="f-disp" font-size="44" font-weight="800" fill="url(#hero-pearl-text)">I ARCHITECT</text>
  <text x="48" y="212" class="f-disp" font-size="44" font-weight="800" fill="url(#hero-gold-text)">INTELLIGENT SYSTEMS.</text>

  <text x="48" y="254" class="f-mono" font-size="10.5" font-weight="700" fill="{t.ink_main}" letter-spacing="0.14em">MULTIMODAL AI &amp; RAG  ·  PYTHON &amp; CORE JAVA  ·  FULL-STACK ENGINEERING</text>

  <text x="48" y="284" class="f-sans" font-size="13.5" fill="{t.ink_sec}">B.Tech Computer Science &amp; Engineering (AI &amp; ML) scholar at <tspan fill="{t.ink_hi}" font-weight="700">Sri Sri University</tspan>.</text>
  <text x="48" y="305" class="f-sans" font-size="13.5" fill="{t.ink_sec}">Engineering emotion-aware multimodal AI, sub-15ms vector RAG engines, and</text>
  <text x="48" y="326" class="f-sans" font-size="13.5" fill="{t.ink_sec}">production full-stack software grounded in real-world latency &amp; safety discipline.</text>

  {terminal_svg}
  {"".join(kpi_svg)}"""

    return wrap_svg(
        W,
        H,
        "Gobind Patel — AI & Full-Stack Systems Architect",
        "B.Tech CSE (AI & ML) student at Sri Sri University (CGPA 8.89/10), 2nd Prize National Hackathon Winner, building multimodal AI, RAG pipelines, and full-stack software.",
        body,
    )


# ============================================================================
# SECTION DIVIDERS (1200 x 54) — Hamish Williams Notched Neural Dividers
# ============================================================================
def build_section_divider(chapter_num: str, eyebrow: str, title: str, t: ThemePalette) -> str:
    W, H = 1200, 54
    p = f"div{chapter_num}"
    body = f"""
  {common_defs(t, p)}
  <!-- Notched Architectural Rule -->
  <path d="M 16 38 H 290 L 304 24 H 1184" fill="none" stroke="{t.divider_line}" stroke-width="1.3" />
  <path d="M 16 38 H 96" fill="none" stroke="{t.gold_main}" stroke-width="2.2" stroke-linecap="round" />
  <circle cx="304" cy="24" r="3" fill="{t.emerald}" />
  <text x="16" y="23" class="f-mono" font-size="10.5" font-weight="800" fill="{t.gold_main}" letter-spacing="0.18em">{esc(chapter_num)} // {esc(eyebrow)}</text>
  <text x="322" y="18" class="f-sans" font-size="13" font-weight="700" fill="{t.ink_hi}" letter-spacing="0.02em">{esc(title)}</text>
  <text x="1184" y="18" text-anchor="end" class="f-mono" font-size="9.5" fill="{t.ink_muted}" letter-spacing="0.12em">GOBINDPATEL2441</text>"""
    return wrap_svg(W, H, f"{chapter_num} — {title}", eyebrow, body)


# ============================================================================
# CLICKABLE CTA & SOCIAL PILLS (Custom Crafted SVG Buttons)
# ============================================================================
def build_cta_pill(label: str, sub: str, accent_kind: str, icon_path: str, t: ThemePalette, width: int = 282) -> str:
    H = 54
    if accent_kind == "gold":
        accent = t.gold_main
        tint_bg = t.gold_tint_bg
        tint_bd = t.gold_tint_stroke
    elif accent_kind == "emerald":
        accent = t.emerald
        tint_bg = t.emerald_tint_bg
        tint_bd = t.emerald_tint_stroke
    else:
        accent = t.cyan
        tint_bg = t.cyan_tint_bg
        tint_bd = t.tile_stroke

    body = f"""
  <rect x="1" y="1" width="{width - 2}" height="{H - 2}" rx="14" fill="{t.card_bg}" stroke="{tint_bd}" stroke-width="1.2" />
  <rect x="10" y="9" width="36" height="36" rx="10" fill="{tint_bg}" stroke="{tint_bd}" stroke-width="1" />
  <g transform="translate(19, 18)" stroke="{accent}" stroke-width="1.7" fill="none" stroke-linecap="round" stroke-linejoin="round">
    {icon_path}
  </g>
  <text x="58" y="25" font-family="'Plus Jakarta Sans', -apple-system, 'Segoe UI', sans-serif" font-size="12.5" font-weight="700" fill="{t.ink_hi}">{esc(label)}</text>
  <text x="58" y="40" font-family="'JetBrains Mono', ui-monospace, Consolas, monospace" font-size="9.5" font-weight="500" fill="{t.ink_muted}">{esc(sub)}</text>
  <text x="{width - 18}" y="31" text-anchor="end" font-family="'JetBrains Mono', monospace" font-size="13" font-weight="700" fill="{accent}">↗</text>"""
    return wrap_svg(width, H, f"{label} — {sub}", f"Navigate to {label}", body)


# ============================================================================
# 4.2 — ABOUT ME ("THE POINT OF VIEW" + "IN THE CURRENT CUT", 1200 x 430)
# ============================================================================
def build_about_bento(t: ThemePalette) -> str:
    W, H = 1200, 430
    tracks = [
        (
            "TRACK 01 · AFFECTIVE & MULTIMODAL AI",
            "Human-Centered Perception",
            [
                "Fusing 30 FPS facial vision (DeepFace & MediaPipe),",
                "BERT text sentiment, and 11+ Indic NLLB-200 scripts",
                "with empathetic local Llama 3 inference.",
            ],
            t.gold_main,
            t.gold_tint_stroke,
        ),
        (
            "TRACK 02 · LOW-LATENCY RAG & AGENTS",
            "Grounded Knowledge Retrieval",
            [
                "Architecting sub-15ms FAISS & ChromaDB vector stores,",
                "anti-hallucination LangChain QA pipelines, and",
                "150+ tok/s Groq LPU streaming interfaces.",
            ],
            t.emerald,
            t.emerald_tint_stroke,
        ),
        (
            "TRACK 03 · FULL-STACK & CORE SYSTEMS",
            "End-to-End Software Craft",
            [
                "Shipping FastAPI, Flask, Node/Express, React 19,",
                "Flutter/Dart, and Core Java OOP systems backed by",
                "MySQL, MongoDB, SQLite, and Docker.",
            ],
            t.cyan,
            t.tile_stroke,
        ),
    ]

    track_cards = []
    tx0, ty0, tw_card, th_card, gap = 48, 252, 356, 136, 18
    for idx, (eyebrow, heading, lines, acc, bd) in enumerate(tracks):
        cx = tx0 + idx * (tw_card + gap)
        t_lines = "".join(
            f'<text x="{cx + 20}" y="{ty0 + 78 + li * 17}" class="f-sans" font-size="11.4" fill="{t.ink_sec}">{esc(line)}</text>'
            for li, line in enumerate(lines)
        )
        track_cards.append(f"""
  <g>
    <rect x="{cx}" y="{ty0}" width="{tw_card}" height="{th_card}" rx="13" fill="{t.tile_bg}" stroke="{bd}" stroke-width="1" />
    <line x1="{cx + 16}" y1="{ty0 + 0.5}" x2="{cx + 116}" y2="{ty0 + 0.5}" stroke="{acc}" stroke-width="2" />
    <text x="{cx + 20}" y="{ty0 + 26}" class="f-mono" font-size="9.5" font-weight="700" fill="{acc}" letter-spacing="0.08em">{esc(eyebrow)}</text>
    <text x="{cx + 20}" y="{ty0 + 50}" class="f-sans" font-size="15.5" font-weight="700" fill="{t.ink_hi}">{esc(heading)}</text>
    {t_lines}
  </g>""")

    body = f"""
  {common_defs(t, "abt")}
  {cinema_shell(W, H, t, "abt")}

  <!-- Top Editorial Split: Left = The Point of View | Right = Identity Metadata -->
  <text x="48" y="60" class="f-mono" font-size="10" font-weight="700" fill="{t.gold_main}" letter-spacing="0.18em">ENGINEERING THESIS</text>
  <text x="48" y="92" class="f-sans" font-size="24" font-weight="800" fill="{t.ink_hi}">Intelligence is only as valuable as its reliability.</text>

  <!-- Vertical Gold Accent Quote Bar -->
  <rect x="48" y="108" width="3" height="82" rx="1.5" fill="{t.gold_main}" />
  <text x="64" y="124" class="f-sans" font-size="13.2" fill="{t.ink_sec}">I design AI systems where machine perception, vector retrieval, and application engineering</text>
  <text x="64" y="145" class="f-sans" font-size="13.2" fill="{t.ink_sec}">reinforce one another — pairing local-first privacy (Ollama, FAISS, ChromaDB) and ultra-fast</text>
  <text x="64" y="166" class="f-sans" font-size="13.2" fill="{t.ink_sec}">Groq LPU inference with deterministic safety guardrails, clean APIs, and tactile interfaces</text>
  <text x="64" y="187" class="f-sans" font-size="13.2" fill="{t.ink_sec}">built for real users across diverse languages and devices.</text>

  <!-- Vertical Divider -->
  <line x1="726" y1="48" x2="726" y2="206" stroke="{t.divider_line}" stroke-width="1" />

  <!-- Right Column: Verified Academic & Identity Telemetry -->
  <text x="754" y="60" class="f-mono" font-size="10" font-weight="700" fill="{t.emerald}" letter-spacing="0.18em">VERIFIED DOSSIER // NOW</text>

  <text x="754" y="88" class="f-mono" font-size="9.5" font-weight="700" fill="{t.ink_muted}">EDUCATION</text>
  <text x="862" y="88" class="f-sans" font-size="12.2" font-weight="700" fill="{t.ink_hi}">B.Tech CSE (AI &amp; ML) · Sri Sri University</text>
  <text x="862" y="105" class="f-mono" font-size="10.5" fill="{t.gold_main}">2023–2027 · CGPA 8.89 / 10 (Distinction)</text>

  <text x="754" y="131" class="f-mono" font-size="9.5" font-weight="700" fill="{t.ink_muted}">ALMA MATER</text>
  <text x="862" y="131" class="f-sans" font-size="12.2" font-weight="600" fill="{t.ink_main}">SAI International School, Bhubaneswar '23</text>

  <text x="754" y="156" class="f-mono" font-size="9.5" font-weight="700" fill="{t.ink_muted}">INTERNSHIPS</text>
  <text x="862" y="156" class="f-sans" font-size="12.2" font-weight="600" fill="{t.ink_main}">OCAC (Govt. of Odisha) · IBM SkillsBuild</text>

  <text x="754" y="181" class="f-mono" font-size="9.5" font-weight="700" fill="{t.ink_muted}">BASE</text>
  <text x="862" y="181" class="f-sans" font-size="12.2" font-weight="600" fill="{t.ink_main}">Bhubaneswar, Odisha, India · gobindpatel.netlify.app</text>

  <!-- Horizontal Divider before "In the current cut" -->
  <line x1="48" y1="220" x2="1152" y2="220" stroke="{t.divider_line}" stroke-width="1" />
  <text x="48" y="241" class="f-mono" font-size="10" font-weight="700" fill="{t.ink_muted}" letter-spacing="0.16em">IN THE CURRENT CUT  —  ACTIVE ENGINEERING PILLARS</text>

  {"".join(track_cards)}"""

    return wrap_svg(W, H, "About Gobind Patel — Engineering Point of View", "Academic record, engineering thesis, and three active engineering focus tracks.", body)


# ============================================================================
# 4.3 — FEATURED PROJECTS (Custom Animated Bento Cards)
#   1) Full-Width Flagship: Sentix Multimodal + Dual-Model ASL (1200 x 350)
#   2) 4 Half-Width Bento Cards (588 x 344 each)
# ============================================================================
def build_project_sentix(t: ThemePalette) -> str:
    W, H = 1200, 350
    body = f"""
  {common_defs(t, "snx")}
  {cinema_shell(W, H, t, "snx", with_beam=False)}
  {corner_brackets(36, 36, W - 72, H - 72, t.gold_main, size=10, opacity=0.4)}

  <!-- Top Header Row -->
  <rect x="48" y="44" width="164" height="24" rx="12" fill="{t.gold_tint_bg}" stroke="{t.gold_tint_stroke}" stroke-width="1" />
  <text x="130" y="60" text-anchor="middle" class="f-mono" font-size="9.5" font-weight="700" fill="{t.gold_main}" letter-spacing="0.08em">FLAGSHIP AI SYSTEM · 01</text>

  <rect x="222" y="44" width="218" height="24" rx="12" fill="{t.emerald_tint_bg}" stroke="{t.emerald_tint_stroke}" stroke-width="1" />
  <text x="331" y="60" text-anchor="middle" class="f-mono" font-size="9.5" font-weight="700" fill="{t.emerald}">MULTIMODAL AFFECT + DUAL ASL</text>

  <text x="1152" y="60" text-anchor="end" class="f-mono" font-size="11" font-weight="700" fill="{t.gold_main}">OPEN REPOSITORY ↗</text>

  <!-- Left Narrative & Capabilities -->
  <text x="48" y="102" class="f-sans" font-size="22" font-weight="800" fill="{t.ink_hi}">SENTIX — Multimodal Affect &amp; Dual-ASL AI Companion</text>
  <text x="48" y="128" class="f-sans" font-size="12.5" fill="{t.ink_sec}">Bridges affective, vocal, visual, and sign-language barriers in real-time human-AI interaction.</text>
  <text x="48" y="147" class="f-sans" font-size="12.5" fill="{t.ink_sec}">Synthesizes facial affect, acoustic &amp; BERT text emotion, bidirectional translation across 12 Indic</text>
  <text x="48" y="166" class="f-sans" font-size="12.5" fill="{t.ink_sec}">languages (Meta NLLB-200), distress guardrails, and Dual-Model ASL fingerspelling &amp; word signs.</text>

  <!-- Key Feature Bullets -->
  <circle cx="54" cy="194" r="3" fill="{t.gold_main}" />
  <text x="66" y="198" class="f-sans" font-size="11.5" fill="{t.ink_main}"><tspan font-weight="700">Dual-Model ASL Studio:</tspan> 126-pt MLP fingerspelling (99.3% val) + 225-pt BiLSTM-Attention (2.03ms)</text>
  <circle cx="54" cy="216" r="3" fill="{t.emerald}" />
  <text x="66" y="220" class="f-sans" font-size="11.5" fill="{t.ink_main}"><tspan font-weight="700">12 Indic Scripts &amp; Safety Gate:</tspan> Auto-detects Hindi, Odia, Bengali, Tamil, Telugu &amp; crisis routing</text>
  <circle cx="54" cy="238" r="3" fill="{t.cyan}" />
  <text x="66" y="242" class="f-sans" font-size="11.5" fill="{t.ink_main}"><tspan font-weight="700">Local Llama 3 Empathy Stream:</tspan> Affect-conditioned NDJSON streaming via Ollama + 5-frame sign gate</text>

  <!-- Tech Stack Pills -->
  {pill_tag(48, 268, 76, 25, "Python 3", t.tile_bg, t.tile_stroke, t.ink_main, 9.8)}
  {pill_tag(132, 268, 76, 25, "PyTorch", t.tile_bg, t.tile_stroke, t.ink_main, 9.8)}
  {pill_tag(216, 268, 88, 25, "MediaPipe", t.tile_bg, t.tile_stroke, t.ink_main, 9.8)}
  {pill_tag(312, 268, 84, 25, "DeepFace", t.tile_bg, t.tile_stroke, t.ink_main, 9.8)}
  {pill_tag(404, 268, 92, 25, "NLLB-200", t.tile_bg, t.gold_tint_stroke, t.gold_main, 9.8)}
  {pill_tag(504, 268, 108, 25, "Ollama Llama 3", t.tile_bg, t.emerald_tint_stroke, t.emerald, 9.8)}
  {pill_tag(620, 268, 66, 25, "Flask", t.tile_bg, t.tile_stroke, t.ink_main, 9.8)}

  <!-- Right Animated Multimodal Neural Architecture Visual Card -->
  <rect x="742" y="84" width="410" height="222" rx="14" fill="{t.tile_bg}" stroke="{t.tile_stroke}" stroke-width="1.2" />
  <text x="762" y="108" class="f-mono" font-size="9.5" font-weight="700" fill="{t.ink_muted}" letter-spacing="0.12em">LIVE MULTIMODAL FUSION ARCHITECTURE</text>

  <!-- Animated Signal Lines from 3 Input Modalities into Fusion Core -->
  <path d="M 856 136 C 888 136, 888 172, 918 172" stroke="{t.gold_main}" stroke-opacity="0.45" stroke-width="1.4" fill="none" />
  <path d="M 856 172 H 918" stroke="{t.emerald}" stroke-opacity="0.45" stroke-width="1.4" fill="none" />
  <path d="M 856 208 C 888 208, 888 172, 918 172" stroke="{t.cyan}" stroke-opacity="0.45" stroke-width="1.4" fill="none" />
  <circle r="2.8" fill="{t.gold_main}">
    <animateMotion dur="2.8s" repeatCount="indefinite" path="M 856 136 C 888 136, 888 172, 918 172" />
  </circle>
  <circle r="2.8" fill="{t.emerald}">
    <animateMotion dur="2.4s" begin="0.7s" repeatCount="indefinite" path="M 856 172 H 918" />
  </circle>
  <circle r="2.8" fill="{t.cyan}">
    <animateMotion dur="3.1s" begin="1.3s" repeatCount="indefinite" path="M 856 208 C 888 208, 888 172, 918 172" />
  </circle>

  <!-- Input Modality Chips -->
  {pill_tag(760, 124, 96, 24, "Vision + ASL", t.card_bg, t.gold_tint_stroke, t.gold_main, 9.0)}
  {pill_tag(760, 160, 96, 24, "BERT + Voice", t.card_bg, t.emerald_tint_stroke, t.emerald, 9.0)}
  {pill_tag(760, 196, 96, 24, "NLLB 12-Lang", t.card_bg, t.tile_stroke, t.cyan, 9.0)}

  <!-- Central Empathy Core Box -->
  <rect x="918" y="146" width="96" height="52" rx="11" fill="{t.card_bg}" stroke="{t.gold_main}" stroke-width="1.2" />
  <text x="966" y="169" text-anchor="middle" class="f-mono" font-size="9.5" font-weight="700" fill="{t.gold_main}">LLAMA 3</text>
  <text x="966" y="184" text-anchor="middle" class="f-mono" font-size="8.2" fill="{t.ink_sec}">Empathy Core</text>

  <!-- Dual Radial Telemetry Gauges on Far Right -->
  {telemetry_ring(1086, 148, 31, 99.3, "99.3%", "ASL MLP", t.emerald, t)}
  {telemetry_ring(1086, 232, 31, 92.0, "2.03ms", "492 FPS", t.gold_main, t)}

  <!-- Bottom Micro-Metric Footnote inside Architecture Box -->
  <text x="762" y="256" class="f-mono" font-size="9.2" fill="{t.ink_sec}">● 5-Frame Consensus Gate</text>
  <text x="762" y="274" class="f-mono" font-size="9.2" fill="{t.ink_sec}">● 54 Dynamic Word Signs</text>
  <text x="762" y="292" class="f-mono" font-size="9.2" fill="{t.emerald}">● Zero-Cloud Local Privacy</text>"""

    return wrap_svg(
        W,
        H,
        "SENTIX — Multimodal Emotion-Aware & ASL AI Companion",
        "Flagship multimodal AI chatbot uniting DeepFace, MediaPipe ASL recognition, BERT affect classification, NLLB-200 Indic translation, and local Llama 3 streaming.",
        body,
    )


def build_bento_project_card(
    prefix: str,
    index_tag: str,
    badge_tag: str,
    title: str,
    desc_lines: list[str],
    highlights: list[str],
    stack: list[str],
    pipe_nodes: list[str],
    ring_pct: float,
    ring_val: str,
    ring_sub: str,
    accent_mode: str,
    t: ThemePalette,
) -> str:
    """588 x 344 Half-Width Clickable Bento Project Showcase Card."""
    W, H = 588, 344
    accent = t.emerald if accent_mode == "emerald" else (t.cyan if accent_mode == "cyan" else t.gold_main)
    tint_bg = t.emerald_tint_bg if accent_mode == "emerald" else (t.cyan_tint_bg if accent_mode == "cyan" else t.gold_tint_bg)
    tint_bd = t.emerald_tint_stroke if accent_mode == "emerald" else (t.tile_stroke if accent_mode == "cyan" else t.gold_tint_stroke)

    desc_svg = "".join(
        f'<text x="38" y="{118 + idx * 18}" class="f-sans" font-size="12" fill="{t.ink_sec}">{esc(line)}</text>'
        for idx, line in enumerate(desc_lines[:3])
    )
    hl_svg = "".join(
        f'<circle cx="43" cy="{180 + idx * 19}" r="2.5" fill="{accent}" />'
        f'<text x="54" y="{184 + idx * 19}" class="f-sans" font-size="11.2" fill="{t.ink_main}">{esc(h)}</text>'
        for idx, h in enumerate(highlights[:2])
    )

    # Mini Animated Architecture Pipeline Strip (y=222..262)
    px, py, pw, ph = 38, 222, 512, 42
    n_count = len(pipe_nodes)
    step_w = (pw - 24) / n_count
    pipe_items = [
        f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{t.tile_bg}" stroke="{t.tile_stroke}" stroke-width="1" />',
        f'<line x1="{px + 28}" y1="{py + 21}" x2="{px + pw - 28}" y2="{py + 21}" stroke="{t.divider_line}" stroke-width="1.4" />',
        f'<circle r="2.6" fill="{accent}"><animateMotion dur="3.6s" repeatCount="indefinite" path="M {px + 28} {py + 21} H {px + pw - 28}" /></circle>',
    ]
    for i, node_lbl in enumerate(pipe_nodes):
        nx = px + 12 + i * step_w + 4
        nw = step_w - 8
        pipe_items.append(pill_tag(nx, py + 10, nw, 22, node_lbl, t.card_bg, tint_bd if i == n_count - 1 else t.tile_stroke, accent if i == n_count - 1 else t.ink_main, 8.8))

    # Stack pills bottom row (y=280)
    sx = 38
    stack_items = []
    for st in stack:
        sw = max(56, len(st) * 7 + 20)
        if sx + sw > 552:
            break
        stack_items.append(pill_tag(sx, 279, sw, 23, st, t.tile_bg, t.tile_stroke, t.ink_sec, 9.2))
        sx += sw + 8

    body = f"""
  {common_defs(t, prefix)}
  {cinema_shell(W, H, t, prefix, pad=10, inner_pad=10)}

  <!-- Top Eyebrow & Badge -->
  <text x="38" y="53" class="f-mono" font-size="10" font-weight="800" fill="{accent}" letter-spacing="0.14em">{esc(index_tag)}</text>
  <rect x="150" y="38" width="{len(badge_tag) * 6.5 + 22:.0f}" height="22" rx="11" fill="{tint_bg}" stroke="{tint_bd}" stroke-width="1" />
  <text x="{150 + (len(badge_tag) * 6.5 + 22) / 2:.1f}" y="53" text-anchor="middle" class="f-mono" font-size="9" font-weight="700" fill="{accent}">{esc(badge_tag)}</text>
  <text x="550" y="53" text-anchor="end" class="f-mono" font-size="11" font-weight="700" fill="{t.gold_main}">REPO ↗</text>

  <!-- Title + Right Radial Telemetry Ring -->
  <text x="38" y="90" class="f-sans" font-size="19.5" font-weight="800" fill="{t.ink_hi}">{esc(title)}</text>
  {telemetry_ring(516, 128, 30, ring_pct, ring_val, ring_sub, accent, t)}

  {desc_svg}
  {hl_svg}
  {"".join(pipe_items)}
  {"".join(stack_items)}"""

    return wrap_svg(W, H, title, " ".join(desc_lines), body)


# ============================================================================
# 4.4 — TECHNOLOGY ECOSYSTEM (6-Domain Architectural Bento, 1200 x 450)
# ============================================================================
def build_tech_ecosystem(t: ThemePalette) -> str:
    W, H = 1200, 474
    domains = [
        (
            "01 // LANGUAGES",
            "Core Programming",
            t.gold_main,
            t.gold_tint_stroke,
            ["Python 3", "Java (Core OOP)", "JavaScript ES6+", "TypeScript", "C", "Dart", "SQL", "HTML5 / CSS3"],
            '<path d="M8 5 L3 10 L8 15 M14 5 L19 10 L14 15" />',
        ),
        (
            "02 // AI, ML & GEN-AI",
            "Intelligence & Perception",
            t.emerald,
            t.emerald_tint_stroke,
            ["PyTorch", "LangChain", "HuggingFace", "Ollama (Llama 3)", "Groq LPU", "DeepFace", "MediaPipe", "OpenCV", "NLLB-200", "spaCy", "Scikit-learn"],
            '<circle cx="11" cy="10" r="3" /><path d="M11 2 V5 M11 15 V18 M3 10 H6 M16 10 H19 M5.5 4.5 L7.5 6.5 M14.5 13.5 L16.5 15.5" />',
        ),
        (
            "03 // FRONTEND & MOBILE",
            "Client & Shader Interfaces",
            t.cyan,
            t.tile_stroke,
            ["React 19", "Flutter", "Tailwind CSS", "Vite", "WebGL / Shaders", "Responsive CSS3", "Jinja2"],
            '<rect x="2" y="3" width="18" height="14" rx="2" /><line x1="2" y1="7" x2="20" y2="7" />',
        ),
        (
            "04 // BACKEND & APIS",
            "Service Architecture",
            t.gold_main,
            t.gold_tint_stroke,
            ["FastAPI", "Flask", "Django", "Node.js", "Express.js", "REST APIs", "NDJSON Streaming", "JWT & CORS"],
            '<rect x="3" y="3" width="16" height="5" rx="1.5" /><rect x="3" y="12" width="16" height="5" rx="1.5" />',
        ),
        (
            "05 // VECTOR & DATA STORES",
            "Retrieval & Persistence",
            t.emerald,
            t.emerald_tint_stroke,
            ["FAISS Vector Index", "ChromaDB", "MySQL", "MongoDB", "Mongoose", "SQLite"],
            '<ellipse cx="11" cy="5" rx="7" ry="2.5" /><path d="M4 5 V15 C4 16.4 7.1 17.5 11 17.5 C14.9 17.5 18 16.4 18 15 V5" />',
        ),
        (
            "06 // DEVOPS & QUALITY",
            "Delivery & Verification",
            t.cyan,
            t.tile_stroke,
            ["Docker & Compose", "Git & GitHub Actions", "Playwright E2E", "Pytest", "Linux / PowerShell", "Netlify", "Google Colab"],
            '<path d="M4 14 L9 9 L13 13 L18 6" /><polyline points="14 6 18 6 18 10" />',
        ),
    ]

    cards_svg = []
    x0, y0, cw, ch, gx, gy = 48, 86, 356, 170, 18, 18
    total_rendered = 0
    for idx, (eyebrow, heading, acc, bd, tags, icon_p) in enumerate(domains):
        col = idx % 3
        row = idx // 3
        cx = x0 + col * (cw + gx)
        cy = y0 + row * (ch + gy)

        # Flow tags across rows inside each 356px card
        tx_cur, ty_cur = cx + 16, cy + 68
        tag_elems = []
        for tg in tags:
            tw = len(tg) * 6.0 + 16
            if tx_cur + tw > cx + cw - 14:
                tx_cur = cx + 16
                ty_cur += 26
            if ty_cur + 21 > cy + ch - 8:
                break
            tag_elems.append(pill_tag(tx_cur, ty_cur, tw, 21, tg, t.card_bg, t.tile_stroke, t.ink_main, 8.9))
            tx_cur += tw + 6
            total_rendered += 1

        cards_svg.append(f"""
  <g>
    <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" fill="{t.tile_bg}" stroke="{bd}" stroke-width="1" />
    <g transform="translate({cx + 18}, {cy + 18})" stroke="{acc}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round">
      {icon_p}
    </g>
    <text x="{cx + 46}" y="{cy + 26}" class="f-mono" font-size="9.2" font-weight="700" fill="{acc}" letter-spacing="0.1em">{esc(eyebrow)}</text>
    <text x="{cx + 46}" y="{cy + 45}" class="f-sans" font-size="14.5" font-weight="800" fill="{t.ink_hi}">{esc(heading)}</text>
    <line x1="{cx + 18}" y1="{cy + 58}" x2="{cx + cw - 18}" y2="{cy + 58}" stroke="{t.divider_line}" stroke-width="1" />
    {"".join(tag_elems)}
  </g>""")

    body = f"""
  {common_defs(t, "tech")}
  {cinema_shell(W, H, t, "tech")}
  <text x="48" y="60" class="f-mono" font-size="10.5" font-weight="700" fill="{t.gold_main}" letter-spacing="0.16em">VERIFIED PRODUCTION ECOSYSTEM  ·  ZERO UNVERIFIED OR DUPLICATE BADGES</text>
  <text x="1152" y="60" text-anchor="end" class="f-mono" font-size="10" fill="{t.ink_muted}">6 ARCHITECTURAL DOMAINS · {total_rendered} VERIFIED TOOLS</text>
  {"".join(cards_svg)}"""

    return wrap_svg(W, H, "Gobind Patel — Verified Technology Ecosystem", "Structured 6-domain technology showcase across Languages, AI/ML, Frontend, Backend, Databases, and DevOps.", body)


# ============================================================================
# 4.5 — GITHUB ANALYTICS DASHBOARD ("PRODUCTION PALETTE", 1200 x 356)
# ============================================================================
def build_analytics_dashboard(t: ThemePalette, stats_override: dict | None = None) -> str:
    W, H = 1200, 356
    st = stats_override or {
        "public_repos": 12,
        "python_repos": 7,
        "total_contributions": 136,
        "longest_streak": 7,
        "followers": 5,
        "authored_volume": "1.93 MB",
        "languages": [
            ("JavaScript (ES6+ / WebGL / Node)", 38.6, "#D4AF37", "735 KB · Portfolio, SENTIX, DebugAI"),
            ("Python (AI / RAG / FastAPI / Flask)", 19.8, "#10B981", "384 KB · 7 of 11 Project Repositories"),
            ("CSS3 (Glassmorphism & Responsive)", 17.0, "#38BDF8", "326 KB · Custom Design Tokens"),
            ("HTML5 (Semantic Templates & UI)", 16.3, "#E5A93B", "314 KB · Interactive Dashboards"),
            ("Dart & C++ (Flutter Cross-Platform)", 8.3, "#A78BFA", "172 KB · AI Resume Analyzer Suite"),
        ],
    }

    # Left Card: GitSkins Cinema "Language Stack / Production Palette" bars
    bars_svg = []
    bx, by0, bar_max_w = 68, 122, 360
    for idx, (lang_lbl, pct, col_hex, note) in enumerate(st["languages"]):
        ry = by0 + idx * 41
        fill_w = max(8.0, bar_max_w * (pct / 100.0))
        bars_svg.append(f"""
  <g>
    <circle cx="{bx}" cy="{ry}" r="4.2" fill="{col_hex}" />
    <text x="{bx + 14}" y="{ry + 4}" class="f-sans" font-size="12" font-weight="700" fill="{t.ink_hi}">{esc(lang_lbl)}</text>
    <text x="{bx + 292}" y="{ry + 4}" text-anchor="end" class="f-mono" font-size="11.5" font-weight="700" fill="{col_hex}">{pct:.1f}%</text>
    <rect x="{bx + 308}" y="{ry - 5}" width="{bar_max_w}" height="8" rx="4" fill="{t.track_bg}" />
    <rect x="{bx + 308}" y="{ry - 5}" width="{fill_w:.1f}" height="8" rx="4" fill="{col_hex}" />
    <text x="{bx + 14}" y="{ry + 18}" class="f-mono" font-size="9" fill="{t.ink_muted}">{esc(note)}</text>
  </g>""")

    # Right 2x2 Verified GitHub Telemetry Tiles
    tiles = [
        ("12", "PUBLIC REPOSITORIES", "11 Original Apps + 1 Profile · 0 Forks", t.gold_main),
        ("7 / 11", "PYTHON AI BACKENDS", "63.6% of Projects Powered by Python AI", t.emerald),
        (str(st["total_contributions"]), "VERIFIED CONTRIBUTIONS", "Feb 2024 – Present · Active Sprint Cadence", t.cyan),
        (f'{st["longest_streak"]} DAYS', "PEAK SPRINT STREAK", "Oct 21 – Oct 27 · Continuous Delivery", t.gold_main),
    ]
    tile_elems = []
    rx0, ry0, tw, th, g = 776, 88, 180, 102, 16
    for idx, (big_v, lbl, sub, acc) in enumerate(tiles):
        c = idx % 2
        r = idx // 2
        tx = rx0 + c * (tw + g)
        ty = ry0 + r * (th + g)
        sub_lines = wrap_words(sub, 25)
        s1 = sub_lines[0] if len(sub_lines) > 0 else ""
        s2 = sub_lines[1] if len(sub_lines) > 1 else ""
        tile_elems.append(f"""
  <g>
    <rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="13" fill="{t.tile_bg}" stroke="{t.tile_stroke}" stroke-width="1" />
    <text x="{tx + 16}" y="{ty + 36}" class="f-mono" font-size="24" font-weight="800" fill="{acc}">{esc(big_v)}</text>
    <text x="{tx + 16}" y="{ty + 56}" class="f-mono" font-size="9" font-weight="700" fill="{t.ink_hi}" letter-spacing="0.06em">{esc(lbl)}</text>
    <text x="{tx + 16}" y="{ty + 74}" class="f-sans" font-size="9.5" fill="{t.ink_muted}">{esc(s1)}</text>
    <text x="{tx + 16}" y="{ty + 88}" class="f-sans" font-size="9.5" fill="{t.ink_muted}">{esc(s2)}</text>
  </g>""")

    body = f"""
  {common_defs(t, "stat")}
  {cinema_shell(W, H, t, "stat")}

  <text x="48" y="60" class="f-sans" font-size="18" font-weight="800" fill="{t.ink_hi}">Authored Codebase Palette &amp; Repository Telemetry</text>
  <text x="1152" y="60" text-anchor="end" class="f-mono" font-size="9.5" fill="{t.emerald}">● VERIFIED VIA GITHUB REST API ({esc(st["authored_volume"])} AUTHORED SOURCE)</text>

  <rect x="48" y="88" width="706" height="226" rx="14" fill="{t.tile_bg}" fill-opacity="0.65" stroke="{t.tile_stroke}" stroke-width="1" />
  <text x="68" y="105" class="f-mono" font-size="9" font-weight="700" fill="{t.ink_muted}" letter-spacing="0.1em">LANGUAGE DISTRIBUTION ACROSS AUTHORED SOURCE (EXCLUDING COMMITTED VIRTUALENV)</text>
  {"".join(bars_svg)}

  {"".join(tile_elems)}"""

    return wrap_svg(W, H, "GitHub Analytics & Authored Language Distribution", "Verified GitHub repository metrics and authored source-code language distribution for GobindPatel2441.", body)


# ============================================================================
# 4.6 — ANIMATED CONTRIBUTION VISUALIZATION (1200 x 306)
#       Real 367-Day 53x7 Matrix + Animated Neural Telemetry Scanner
# ============================================================================
def build_neural_heatmap(
    t: ThemePalette,
    days_data: list[dict] | None = None,
    total_contributions: int | None = None,
) -> str:
    W, H = 1200, 306
    data_path = ASSETS_DIR / "contribution" / "contributions-data.json"
    if days_data is None and data_path.exists():
        raw = data_path.read_text(encoding="utf-8-sig")
        days_data = json.loads(raw)
    days_data = days_data or []

    level_colors = {
        0: t.heat_0,
        1: t.heat_1,
        2: t.heat_2,
        3: t.heat_3,
        4: t.heat_4,
    }

    gx0, gy0 = 84, 108
    cell, pitch = 14, 19
    cells_svg = []
    month_labels = []
    seen_months = set()

    for idx, item in enumerate(days_data):
        dt_str = item["date"]
        lvl = int(item.get("level", 0))
        dt = datetime.strptime(dt_str, "%Y-%m-%d")
        # Calculate column (week) & row (Sun=0..Sat=6)
        if idx == 0:
            first_dt = dt
            first_dow = (first_dt.weekday() + 1) % 7
        offset_days = (dt - first_dt).days + first_dow
        col = offset_days // 7
        row = offset_days % 7
        if col >= 54:
            continue
        cx = gx0 + col * pitch
        cy = gy0 + row * pitch
        fill_c = level_colors.get(lvl, t.heat_0)
        stroke_attr = f' stroke="{t.gold_main}" stroke-width="0.9"' if lvl == 4 else ""
        cells_svg.append(
            f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" rx="3.5" fill="{fill_c}"{stroke_attr} />'
        )
        ym = (dt.year, dt.month)
        if dt.day <= 7 and ym not in seen_months:
            seen_months.add(ym)
            month_labels.append(
                f'<text x="{cx}" y="{gy0 - 10}" class="f-mono" font-size="9.2" fill="{t.ink_muted}">{dt.strftime("%b")}</text>'
            )

    total_cols = 53
    grid_w = total_cols * pitch
    grid_h = 7 * pitch - 5

    # Day-of-week labels
    dow_svg = [
        f'<text x="{gx0 - 12}" y="{gy0 + 1 * pitch + 11}" text-anchor="end" class="f-mono" font-size="9" fill="{t.ink_muted}">Mon</text>',
        f'<text x="{gx0 - 12}" y="{gy0 + 3 * pitch + 11}" text-anchor="end" class="f-mono" font-size="9" fill="{t.ink_muted}">Wed</text>',
        f'<text x="{gx0 - 12}" y="{gy0 + 5 * pitch + 11}" text-anchor="end" class="f-mono" font-size="9" fill="{t.ink_muted}">Fri</text>',
    ]

    active_days = sum(1 for d in days_data if int(d.get("level", 0)) > 0)
    date_span = f"{days_data[0]['date']} → {days_data[-1]['date']}" if days_data else "Last 12 Months"

    # Legend squares
    lx = 980
    ly = 258
    legend_svg = [f'<text x="{lx - 10}" y="{ly + 10}" text-anchor="end" class="f-mono" font-size="9.2" fill="{t.ink_muted}">Less</text>']
    for li in range(5):
        legend_svg.append(
            f'<rect x="{lx + li * 18}" y="{ly}" width="13" height="13" rx="3" fill="{level_colors[li]}" />'
        )
    legend_svg.append(f'<text x="{lx + 5 * 18 + 4}" y="{ly + 10}" class="f-mono" font-size="9.2" fill="{t.ink_muted}">Peak</text>')

    body = f"""
  {common_defs(t, "heat")}
  <defs>
    <linearGradient id="heat-scan" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t.emerald}" stop-opacity="0" />
      <stop offset="50%" stop-color="{t.gold_main}" stop-opacity="0.22" />
      <stop offset="100%" stop-color="{t.emerald}" stop-opacity="0" />
    </linearGradient>
    <clipPath id="heat-clip">
      <rect x="{gx0}" y="{gy0}" width="{grid_w}" height="{grid_h}" rx="6" />
    </clipPath>
  </defs>
  {cinema_shell(W, H, t, "heat")}

  <text x="48" y="60" class="f-sans" font-size="18" font-weight="800" fill="{t.ink_hi}">53-Week Neural Contribution Matrix</text>
  <text x="392" y="60" class="f-mono" font-size="10" font-weight="600" fill="{t.emerald}">● {total_contributions if total_contributions is not None else "—"} CONTRIBUTIONS  ·  {active_days} ACTIVE DAYS</text>
  <text x="1152" y="60" text-anchor="end" class="f-mono" font-size="9.5" fill="{t.ink_muted}">{esc(date_span)} · AUTO-SYNCED</text>

  {"".join(month_labels)}
  {"".join(dow_svg)}
  {"".join(cells_svg)}

  <!-- Animated Neural Telemetry Scanner Beam across the 53-Week Matrix -->
  <g clip-path="url(#heat-clip)">
    <rect x="{gx0 - 90}" y="{gy0}" width="90" height="{grid_h}" fill="url(#heat-scan)">
      <animate attributeName="x" from="{gx0 - 90}" to="{gx0 + grid_w + 20}" dur="7.5s" repeatCount="indefinite" />
    </rect>
  </g>

  <text x="84" y="268" class="f-mono" font-size="9.5" fill="{t.ink_sec}">Peak Sprints: Apr 2026 (Resume Analyzer &amp; RAG) · May–Jul 2026 (Sentix &amp; SyntaxSage) · Oct–Nov 2026 (7-Day Portfolio &amp; Multimodal ASL Sprint)</text>
  {"".join(legend_svg)}"""

    return wrap_svg(W, H, "Gobind Patel — Verified 53-Week Contribution Matrix", "Animated 367-day GitHub contribution heatmap rendered directly from verified daily activity.", body)


# ============================================================================
# 4.7 — CERTIFICATIONS, INTERNSHIPS & HONORS (1200 x 426)
# ============================================================================
def build_credentials_deck(t: ThemePalette) -> str:
    W, H = 1200, 426
    creds = [
        (
            "NATIONAL HACKATHON HONOR · JAN 2026",
            "2nd Prize — CHAKRAVYUH 1.0",
            "GITA Autonomous College & Sri Sri University",
            "36-hour national sprint · Built Decision Diary (Human-AI Memory Continuity).",
            "VERIFIED WINNER",
            t.gold_main,
            t.gold_tint_stroke,
        ),
        (
            "ACADEMIC DISTINCTION · 2023–2027",
            "B.Tech CSE (AI & ML) — 8.89 CGPA",
            "Faculty of Engineering & Tech, Sri Sri University",
            "First Division with Distinction across Semesters I–VI official transcript.",
            "ID: FET-BAML-2023-27-022",
            t.emerald,
            t.emerald_tint_stroke,
        ),
        (
            "GOVT. OF INDIA ACCREDITED · JUN 2026",
            "Generative AI Specialist",
            "CTTC, Ministry of MSME, Government of India",
            "Deep Learning, RNN/LSTM, HuggingFace, LangChain & enterprise RAG pipelines.",
            "ID: BBST462605000086",
            t.gold_main,
            t.gold_tint_stroke,
        ),
        (
            "INDUSTRY ARCHITECT · AUG 2025 & 2024",
            "Agentic AI Architect & AI Intern",
            "IBM SkillsBuild & CSRBOX Foundation",
            "Autonomous multi-agent orchestration workflows & ML model evaluation.",
            "ID: AAI2025CSRBOX4413",
            t.cyan,
            t.tile_stroke,
        ),
        (
            "STATE GOVT. INTERNSHIP · AUG 2025",
            "Full-Stack Software Engineering",
            "OCAC, Dept. of Electronics & IT, Govt. of Odisha",
            "Engineered responsive full-stack web modules with Python, JS, and MySQL.",
            "ID: SENG-01256200225",
            t.emerald,
            t.emerald_tint_stroke,
        ),
        (
            "GOVT. OF INDIA ACCREDITED · 2024–2025",
            "Python/Django & C Systems Certs",
            "CTTC, Ministry of MSME, Government of India",
            "Industrial OOP, Django full-stack architecture, ANSI C pointers & memory.",
            "BBST202405000849 · 1137",
            t.cyan,
            t.tile_stroke,
        ),
    ]

    cards = []
    x0, y0, cw, ch, gx, gy = 48, 86, 356, 146, 18, 16
    for idx, (eyebrow, title, issuer, summary, cred_id, acc, bd) in enumerate(creds):
        col = idx % 3
        row = idx // 3
        cx = x0 + col * (cw + gx)
        cy = y0 + row * (ch + gy)
        sum_lines = wrap_words(summary, 50)
        sl1 = sum_lines[0] if len(sum_lines) > 0 else ""
        sl2 = sum_lines[1] if len(sum_lines) > 1 else ""
        cards.append(f"""
  <g>
    <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="13" fill="{t.tile_bg}" stroke="{bd}" stroke-width="1" />
    <text x="{cx + 18}" y="{cy + 24}" class="f-mono" font-size="8.8" font-weight="700" fill="{acc}" letter-spacing="0.08em">{esc(eyebrow)}</text>
    <text x="{cx + 18}" y="{cy + 47}" class="f-sans" font-size="15" font-weight="800" fill="{t.ink_hi}">{esc(title)}</text>
    <text x="{cx + 18}" y="{cy + 66}" class="f-sans" font-size="11.2" font-weight="600" fill="{t.ink_main}">{esc(issuer)}</text>
    <text x="{cx + 18}" y="{cy + 87}" class="f-sans" font-size="10.7" fill="{t.ink_sec}">{esc(sl1)}</text>
    <text x="{cx + 18}" y="{cy + 103}" class="f-sans" font-size="10.7" fill="{t.ink_sec}">{esc(sl2)}</text>
    <rect x="{cx + 18}" y="{cy + 114}" width="{min(cw - 36, len(cred_id) * 6.4 + 20):.0f}" height="20" rx="10" fill="{t.card_bg}" stroke="{t.tile_stroke}" stroke-width="1" />
    <text x="{cx + 28}" y="{cy + 128}" class="f-mono" font-size="8.8" font-weight="700" fill="{acc}">{esc(cred_id)}</text>
  </g>""")

    body = f"""
  {common_defs(t, "crd")}
  {cinema_shell(W, H, t, "crd")}
  <text x="48" y="60" class="f-sans" font-size="18" font-weight="800" fill="{t.ink_hi}">Verified Honors, Government Accreditations &amp; Engineering Internships</text>
  <text x="1152" y="60" text-anchor="end" class="f-mono" font-size="9.5" fill="{t.gold_main}">CREDENTIAL VAULT · GOBINDPATEL.NETLIFY.APP</text>
  {"".join(cards)}"""

    return wrap_svg(W, H, "Gobind Patel — Verified Certifications & Achievements", "Verified hackathon honors, academic transcript distinction, MSME Government of India certifications, OCAC internship, and IBM SkillsBuild credentials.", body)


# ============================================================================
# 4.9 — CUSTOM ANIMATED FOOTER (1200 x 186)
# ============================================================================
def build_footer(t: ThemePalette) -> str:
    W, H = 1200, 186
    nodes = [
        (72, 52), (186, 38), (310, 66), (455, 44), (600, 64),
        (745, 44), (890, 66), (1014, 38), (1128, 52),
    ]
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8)]

    body = f"""
  {common_defs(t, "ftr")}
  {cinema_shell(W, H, t, "ftr", with_beam=True)}
  {constellation_mesh(nodes, edges, t.gold_main, t.is_dark)}

  <text x="600" y="66" text-anchor="middle" class="f-mono" font-size="10" font-weight="700" fill="{t.gold_main}" letter-spacing="0.24em">KEEP THE ARCHITECTURE MOVING</text>
  <text x="600" y="99" text-anchor="middle" class="f-disp" font-size="25" font-weight="800" fill="url(#ftr-pearl-text)">ENGINEERED WITH PRECISION BY <tspan fill="url(#ftr-gold-text)">GOBIND PATEL</tspan></text>

  <g transform="translate(382, 118)">
    <rect x="0" y="0" width="436" height="28" rx="14" fill="{t.tile_bg}" stroke="{t.tile_stroke}" stroke-width="1" />
    {status_beacon(20, 14, t.emerald)}
    <text x="36" y="18" class="f-mono" font-size="9.8" font-weight="600" fill="{t.ink_sec}">OPEN TO AI/ML, GEN-AI &amp; SOFTWARE ENGINEERING ROLES · BHUBANESWAR, IN</text>
  </g>"""

    return wrap_svg(W, H, "Gobind Patel — Portfolio Footer", "Closing animated constellation footer for Gobind Patel's GitHub profile.", body)


def generate_all() -> list[Path]:
    generated: list[Path] = []

    # 1. Hero + About + Tech + Analytics + Heatmap + Credentials + Footer
    generated += write_pair("hero", build_hero)
    generated += write_pair("about-bento", build_about_bento)
    generated += write_pair("tech-ecosystem", build_tech_ecosystem)
    generated += write_pair("analytics-dashboard", build_analytics_dashboard)
    generated += write_pair("contribution/neural-heatmap", build_neural_heatmap)
    generated += write_pair("credentials-deck", build_credentials_deck)
    generated += write_pair("footer", build_footer)

    # 2. Section Dividers
    dividers = [
        ("01", "POINT OF VIEW", "Identity & Engineering Thesis"),
        ("02", "FEATURED REEL", "Selected Production & Research Systems"),
        ("03", "SYSTEM ARCHITECTURE", "Verified Technology Ecosystem"),
        ("04", "GITHUB TELEMETRY", "Codebase Composition & Contribution Matrix"),
        ("05", "VERIFIED CREDENTIALS", "National Honors, Accreditations & Internships"),
        ("06", "DIRECT CHANNELS", "Collaborate & Connect"),
    ]
    for num, eye, ttl in dividers:
        generated += write_pair(
            f"section-dividers/divider-{num}",
            lambda theme, n=num, e=eye, tt=ttl: build_section_divider(n, e, tt, theme),
        )

    # 3. Featured Project Illustrations (Flagship Full-Width + 4 Bento Showcases)
    generated += write_pair("project-illustrations/sentix-multimodal", build_project_sentix)

    generated += write_pair(
        "project-illustrations/medical-rag",
        lambda theme: build_bento_project_card(
            prefix="med",
            index_tag="PROJECT 02",
            badge_tag="CLINICAL RAG · GROQ LPU",
            title="Medical AI Assistant — FAISS RAG",
            desc_lines=[
                "Grounded clinical question-answering system retrieving dense",
                "384-d semantic vectors from medical PDFs with strict anti-",
                "hallucination prompt boundaries and multi-turn session state.",
            ],
            highlights=[
                "Sub-15ms local FAISS similarity lookup via MiniLM-L6-v2",
                "150+ tokens/sec inference on Llama-3.3-70B via Groq LPU",
            ],
            stack=["Python", "Flask", "LangChain", "FAISS", "HuggingFace", "Groq API"],
            pipe_nodes=["Clinical PDF", "MiniLM 384d", "FAISS <15ms", "Groq 70B"],
            ring_pct=94.0,
            ring_val="150+",
            ring_sub="TOK/SEC",
            accent_mode="emerald",
            t=theme,
        ),
    )

    generated += write_pair(
        "project-illustrations/ollama-rag-search",
        lambda theme: build_bento_project_card(
            prefix="rag",
            index_tag="PROJECT 03",
            badge_tag="LOCAL-FIRST · ZERO API KEYS",
            title="Production AI RAG Search Engine",
            desc_lines=[
                "Privacy-preserving document intelligence engine supporting",
                "PDF, DOCX, Markdown & TXT ingestion with cited answers,",
                "structured summaries, and real-time token streaming.",
            ],
            highlights=[
                "Query router + ChromaDB vector index + persistent chat state",
                "100% local execution via Ollama with Docker deployment setup",
            ],
            stack=["FastAPI", "React", "ChromaDB", "Ollama", "Docker", "Python"],
            pipe_nodes=["Multi-Doc", "FastAPI", "ChromaDB", "Ollama LLM"],
            ring_pct=100.0,
            ring_val="100%",
            ring_sub="LOCAL AI",
            accent_mode="gold",
            t=theme,
        ),
    )

    generated += write_pair(
        "project-illustrations/resume-analyzer",
        lambda theme: build_bento_project_card(
            prefix="ats",
            index_tag="PROJECT 04",
            badge_tag="CROSS-PLATFORM SAAS",
            title="AI Resume Analyzer & ATS Engine",
            desc_lines=[
                "Full-stack Flutter & Node.js SaaS benchmarking resumes",
                "against target engineering roles with weighted ATS scores,",
                "gap diagnostics, and persistent career goal tracking.",
            ],
            highlights=[
                "Weighted 0–100 role-fit scoring + actionable rewrite steps",
                "Containerized Node backend (Docker Compose) + 0.2ms theming",
            ],
            stack=["Flutter", "Dart", "Node.js", "Docker", "C++ Shell"],
            pipe_nodes=["Resume", "Node API", "AI Scorer", "ATS 0-100"],
            ring_pct=88.0,
            ring_val="0-100",
            ring_sub="ATS ENGINE",
            accent_mode="cyan",
            t=theme,
        ),
    )

    generated += write_pair(
        "project-illustrations/debug-ai",
        lambda theme: build_bento_project_card(
            prefix="dbg",
            index_tag="PROJECT 05",
            badge_tag="DEV INTELLIGENCE SUITE",
            title="DebugAI — Error & Log Diagnostics",
            desc_lines=[
                "Full-stack developer diagnostic platform transforming cryptic",
                "stack traces and raw .log/.json files into root-cause fixes,",
                "severity classifications, and persistent MongoDB history.",
            ],
            highlights=[
                "Automated INFO → CRITICAL log parser + offline regex engine",
                "Node.js + Express + Mongoose API paired with Vite dashboard",
            ],
            stack=["Node.js", "Express", "MongoDB", "Vite", "JavaScript"],
            pipe_nodes=["Stack/Logs", "Regex+AI", "Express", "MongoDB"],
            ring_pct=90.0,
            ring_val="4-TIER",
            ring_sub="LOG PARSER",
            accent_mode="gold",
            t=theme,
        ),
    )

    # 4. Clickable Social & CTA Pills (282px wide -> 4 across = ~1140px or centered wrap)
    pills = [
        (
            "pills/cta-portfolio",
            "Live Portfolio",
            "gobindpatel.netlify.app",
            "gold",
            '<circle cx="9" cy="9" r="7.5" /><ellipse cx="9" cy="9" rx="3.5" ry="7.5" /><line x1="1.8" y1="9" x2="16.2" y2="9" />',
        ),
        (
            "pills/cta-linkedin",
            "LinkedIn",
            "in/gobind-patel-807347320",
            "cyan",
            '<rect x="2" y="2" width="14" height="14" rx="2.5" /><line x1="6" y1="8" x2="6" y2="13" /><circle cx="6" cy="5.3" r="0.8" fill="currentColor" /><path d="M9.5 13 V9.8 C9.5 8.5 12.5 8.5 12.5 9.8 V13" />',
        ),
        (
            "pills/cta-email",
            "Direct Email",
            "gobindpatel2005@gmail.com",
            "emerald",
            '<rect x="1.5" y="3.5" width="15" height="11" rx="2" /><polyline points="2 4.5 9 9.5 16 4.5" />',
        ),
        (
            "pills/cta-github",
            "GitHub Repositories",
            "github.com/GobindPatel2441",
            "gold",
            '<path d="M6.5 14.5 C3.5 15.3 3.5 12.8 2.2 12.4 M11.5 16 V13.4 C11.5 12.6 11.2 12.1 10.7 11.7 C13.2 11.4 15.8 10.5 15.8 6.4 C15.8 5.3 15.4 4.4 14.7 3.7 C15 2.9 15 1.9 14.6 1.1 C14.6 1.1 13.7 0.8 11.6 2.2 C10 1.8 8.2 1.8 6.6 2.2 C4.5 0.8 3.6 1.1 3.6 1.1 C3.2 1.9 3.2 2.9 3.5 3.7 C2.8 4.4 2.4 5.3 2.4 6.4 C2.4 10.5 5 11.4 7.5 11.7 C7 12.1 6.7 12.7 6.7 13.4 V16" />',
        ),
    ]
    for rel, lbl, sub, kind, ic in pills:
        generated += write_pair(rel, lambda theme, l=lbl, s=sub, k=kind, i=ic: build_cta_pill(l, s, k, i, theme))

    return generated


if __name__ == "__main__":
    files = generate_all()
    print(f"Generated {len(files)} SVG assets cleanly.")
