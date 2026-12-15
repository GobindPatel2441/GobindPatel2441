"""
Dual-Theme SVG Design System Primitives for Gobind Patel's GitHub Profile.
Aesthetic Direction: OBSIDIAN CINEMA // NEURAL ATELIER
Fuses GitSkins Cinema atmospheric double-rimmed glass decks with Gobind Patel's
signature Obsidian & Champagne Gold brand system + Bio-Emerald live telemetry.
"""

from __future__ import annotations
from dataclasses import dataclass
import html


@dataclass(frozen=True)
class ThemePalette:
    name: str
    is_dark: bool
    canvas_bg: str
    rim_fill_start: str
    rim_fill_mid: str
    rim_fill_end: str
    rim_stroke: str
    card_bg: str
    card_bg_alt: str
    tile_bg: str
    tile_stroke: str
    card_stroke: str
    specular_top: str
    gold_hi: str
    gold_main: str
    gold_low: str
    gold_tint_bg: str
    gold_tint_stroke: str
    emerald: str
    emerald_tint_bg: str
    emerald_tint_stroke: str
    cyan: str
    cyan_tint_bg: str
    amber: str
    ink_hi: str
    ink_main: str
    ink_sec: str
    ink_muted: str
    divider_line: str
    track_bg: str
    heat_0: str
    heat_1: str
    heat_2: str
    heat_3: str
    heat_4: str
    terminal_bg: str
    terminal_bar: str


DARK_THEME = ThemePalette(
    name="dark",
    is_dark=True,
    canvas_bg="#07090D",
    rim_fill_start="#1A1710",
    rim_fill_mid="#0D1718",
    rim_fill_end="#12141E",
    rim_stroke="#2D2920",
    card_bg="#0C0F16",
    card_bg_alt="#0F131C",
    tile_bg="#141924",
    tile_stroke="#232938",
    card_stroke="#26231D",
    specular_top="#F7E7C4",
    gold_hi="#FFF5EB",
    gold_main="#D4AF37",
    gold_low="#8C6D4F",
    gold_tint_bg="#1C1810",
    gold_tint_stroke="#4A3D1F",
    emerald="#10B981",
    emerald_tint_bg="#0B1F1A",
    emerald_tint_stroke="#164E3E",
    cyan="#38BDF8",
    cyan_tint_bg="#0C1D29",
    amber="#E5A93B",
    ink_hi="#FFFFFF",
    ink_main="#F4EBE2",
    ink_sec="#B3A99E",
    ink_muted="#756E66",
    divider_line="#222632",
    track_bg="#1A202E",
    heat_0="#141923",
    heat_1="#12382B",
    heat_2="#0E6B4D",
    heat_3="#10B981",
    heat_4="#D4AF37",
    terminal_bg="#090B10",
    terminal_bar="#121620",
)

LIGHT_THEME = ThemePalette(
    name="light",
    is_dark=False,
    canvas_bg="#F6F3EC",
    rim_fill_start="#EAE3D3",
    rim_fill_mid="#E2ECE7",
    rim_fill_end="#E7E9F0",
    rim_stroke="#D5CCB8",
    card_bg="#FFFFFF",
    card_bg_alt="#FCFBF8",
    tile_bg="#F5F2EA",
    tile_stroke="#E2DDD0",
    card_stroke="#DFD7C5",
    specular_top="#9B7640",
    gold_hi="#2C2010",
    gold_main="#9B7428",
    gold_low="#6E501A",
    gold_tint_bg="#F7F1E1",
    gold_tint_stroke="#D8C496",
    emerald="#059669",
    emerald_tint_bg="#E6F6F0",
    emerald_tint_stroke="#A7DFCA",
    cyan="#0284C7",
    cyan_tint_bg="#E6F3FA",
    amber="#B45309",
    ink_hi="#14110D",
    ink_main="#1E1A14",
    ink_sec="#554E44",
    ink_muted="#7E766A",
    divider_line="#E4DFD3",
    track_bg="#E8E4DA",
    heat_0="#ECE8DE",
    heat_1="#B7E4D1",
    heat_2="#52B793",
    heat_3="#059669",
    heat_4="#9B7428",
    terminal_bg="#F3F0E8",
    terminal_bar="#E8E3D7",
)

FONT_DISPLAY = "'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
FONT_SANS = "'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, 'Cascadia Code', Menlo, Consolas, monospace"


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def common_defs(t: ThemePalette, prefix: str = "g") -> str:
    """Shared SVG gradients, aurora filters, and reduced-motion-safe CSS."""
    aurora_op_1 = "0.22" if t.is_dark else "0.28"
    aurora_op_2 = "0.16" if t.is_dark else "0.20"
    spec_op = "0.55" if t.is_dark else "0.40"

    return f"""
  <defs>
    <linearGradient id="{prefix}-rim" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t.rim_fill_start}" />
      <stop offset="52%" stop-color="{t.rim_fill_mid}" />
      <stop offset="100%" stop-color="{t.rim_fill_end}" />
    </linearGradient>
    <linearGradient id="{prefix}-rim-border" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t.gold_main}" stop-opacity="0.45" />
      <stop offset="50%" stop-color="{t.emerald}" stop-opacity="0.28" />
      <stop offset="100%" stop-color="{t.gold_low}" stop-opacity="0.35" />
    </linearGradient>
    <linearGradient id="{prefix}-specular" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t.specular_top}" stop-opacity="0.0" />
      <stop offset="30%" stop-color="{t.specular_top}" stop-opacity="{spec_op}" />
      <stop offset="70%" stop-color="{t.emerald}" stop-opacity="0.32" />
      <stop offset="100%" stop-color="{t.specular_top}" stop-opacity="0.0" />
    </linearGradient>
    <linearGradient id="{prefix}-gold-text" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t.specular_top}" />
      <stop offset="52%" stop-color="{t.gold_main}" />
      <stop offset="100%" stop-color="{t.gold_low}" />
    </linearGradient>
    <linearGradient id="{prefix}-pearl-text" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t.ink_hi}" />
      <stop offset="100%" stop-color="{t.ink_sec}" />
    </linearGradient>
    <linearGradient id="{prefix}-bar-gold" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t.gold_main}" />
      <stop offset="100%" stop-color="{t.specular_top}" />
    </linearGradient>
    <linearGradient id="{prefix}-bar-emerald" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t.emerald}" />
      <stop offset="100%" stop-color="{t.cyan}" />
    </linearGradient>
    <radialGradient id="{prefix}-orb-gold" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t.gold_main}" stop-opacity="{aurora_op_1}" />
      <stop offset="100%" stop-color="{t.gold_main}" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="{prefix}-orb-emerald" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{t.emerald}" stop-opacity="{aurora_op_2}" />
      <stop offset="100%" stop-color="{t.emerald}" stop-opacity="0" />
    </radialGradient>
    <filter id="{prefix}-soft-glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
    <style>
      .f-disp {{ font-family: {FONT_DISPLAY}; letter-spacing: -0.025em; }}
      .f-sans {{ font-family: {FONT_SANS}; }}
      .f-mono {{ font-family: {FONT_MONO}; }}
      @keyframes cursorBlink {{
        0%, 48% {{ opacity: 1; }}
        50%, 98% {{ opacity: 0.12; }}
        100% {{ opacity: 1; }}
      }}
      @keyframes nodePulse {{
        0%, 100% {{ opacity: 0.30; }}
        50% {{ opacity: 0.85; }}
      }}
      .cursor-blink {{ animation: cursorBlink 1.15s infinite; }}
      .node-p1 {{ animation: nodePulse 4.8s ease-in-out infinite; }}
      .node-p2 {{ animation: nodePulse 6.2s ease-in-out 1.4s infinite; }}
      .node-p3 {{ animation: nodePulse 5.4s ease-in-out 2.6s infinite; }}
      @media (prefers-reduced-motion: reduce) {{
        .cursor-blink, .node-p1, .node-p2, .node-p3 {{ animation: none !important; }}
        animate, animateMotion, animateTransform {{ display: none !important; }}
      }}
    </style>
  </defs>"""


def cinema_shell(
    width: int,
    height: int,
    t: ThemePalette,
    prefix: str = "g",
    pad: int = 12,
    inner_pad: int = 12,
    with_beam: bool = False,
) -> str:
    """
    Renders the outer GitSkins Cinema aurora-rimmed glass deck + inner obsidian card.
    Outer canvas: (0,0,width,height) rx=24
    Aurora rim: (pad, pad, width-2*pad, height-2*pad) rx=20
    Inner card: (pad+inner_pad, pad+inner_pad, width-2*(pad+inner_pad), height-2*(pad+inner_pad)) rx=16
    """
    rx_outer = 22
    rx_rim = 19
    rx_card = 15
    rim_x, rim_y = pad, pad
    rim_w, rim_h = width - 2 * pad, height - 2 * pad
    cx, cy = pad + inner_pad, pad + inner_pad
    cw, ch = width - 2 * (pad + inner_pad), height - 2 * (pad + inner_pad)

    beam_svg = ""
    if with_beam:
        beam_svg = f"""
  <!-- SmoothUI-inspired 4-layer tapered perimeter BorderBeam -->
  <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="{rx_card}" fill="none"
        stroke="{t.gold_main}" stroke-width="2.2" stroke-opacity="0.28"
        pathLength="100" stroke-dasharray="16 84" filter="url(#{prefix}-soft-glow)">
    <animate attributeName="stroke-dashoffset" from="100" to="0" dur="9s" repeatCount="indefinite" />
  </rect>
  <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="{rx_card}" fill="none"
        stroke="{t.specular_top}" stroke-width="1.3" stroke-opacity="0.85"
        pathLength="100" stroke-dasharray="8 92">
    <animate attributeName="stroke-dashoffset" from="100" to="0" dur="9s" repeatCount="indefinite" />
  </rect>"""

    return f"""
  <!-- Outer Canvas -->
  <rect x="0" y="0" width="{width}" height="{height}" rx="{rx_outer}" fill="{t.canvas_bg}" />
  <!-- Cinema Atmospheric Aurora Rim -->
  <rect x="{rim_x}" y="{rim_y}" width="{rim_w}" height="{rim_h}" rx="{rx_rim}"
        fill="url(#{prefix}-rim)" stroke="url(#{prefix}-rim-border)" stroke-width="1" />
  <ellipse cx="{int(width * 0.22)}" cy="{int(height * 0.18)}" rx="{int(width * 0.28)}" ry="{int(height * 0.42)}" fill="url(#{prefix}-orb-gold)" />
  <ellipse cx="{int(width * 0.80)}" cy="{int(height * 0.82)}" rx="{int(width * 0.26)}" ry="{int(height * 0.40)}" fill="url(#{prefix}-orb-emerald)" />
  <!-- Inner Primary Glass Card -->
  <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="{rx_card}"
        fill="{t.card_bg}" fill-opacity="0.93" stroke="{t.card_stroke}" stroke-width="1" />
  <!-- Top Specular Highlight Line -->
  <line x1="{cx + 24}" y1="{cy + 0.5}" x2="{cx + cw - 24}" y2="{cy + 0.5}"
        stroke="url(#{prefix}-specular)" stroke-width="1.4" />{beam_svg}"""


def corner_brackets(x: float, y: float, w: float, h: float, color: str, size: int = 10, opacity: float = 0.55) -> str:
    """Architectural L-corner pins inspired by Gobind's MyWebsite & Cinematic Portfolio."""
    x2, y2 = x + w, y + h
    return f"""
  <g stroke="{color}" stroke-width="1.2" stroke-opacity="{opacity}" fill="none" stroke-linecap="square">
    <path d="M {x} {y + size} V {y} H {x + size}" />
    <path d="M {x2 - size} {y} H {x2} V {y + size}" />
    <path d="M {x} {y2 - size} V {y2} H {x + size}" />
    <path d="M {x2 - size} {y2} H {x2} V {y2 - size}" />
  </g>"""


def constellation_mesh(nodes: list[tuple[int, int]], edges: list[tuple[int, int]], color: str, is_dark: bool) -> str:
    """Vanta.NET-inspired golden neural constellation backdrop."""
    edge_op = "0.13" if is_dark else "0.18"
    parts = [f'<g class="constellation">']
    for i, j in edges:
        x1, y1 = nodes[i]
        x2, y2 = nodes[j]
        parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-opacity="{edge_op}" stroke-width="0.8" />'
        )
    classes = ["node-p1", "node-p2", "node-p3"]
    for idx, (nx, ny) in enumerate(nodes):
        cls = classes[idx % 3]
        r = "1.9" if idx % 4 == 0 else "1.3"
        parts.append(f'<circle cx="{nx}" cy="{ny}" r="{r}" fill="{color}" class="{cls}" />')
    parts.append("</g>")
    return "\n  ".join(parts)


def status_beacon(cx: float, cy: float, color: str) -> str:
    """Unlumen GlowingBadge-inspired pulsing live telemetry beacon."""
    return f"""
  <g>
    <circle cx="{cx}" cy="{cy}" r="3.5" fill="{color}" opacity="0.45">
      <animate attributeName="r" values="3.5;8.5;3.5" dur="2.4s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="0.65;0.0;0.65" dur="2.4s" repeatCount="indefinite" />
    </circle>
    <circle cx="{cx}" cy="{cy}" r="3.2" fill="{color}" />
  </g>"""


def telemetry_ring(
    cx: float,
    cy: float,
    radius: float,
    pct: float,
    value_label: str,
    sub_label: str,
    stroke_color: str,
    t: ThemePalette,
) -> str:
    """GitSkins Cinema-style circular progress/accuracy ring gauge."""
    dash = max(1.0, min(100.0, pct))
    gap = 100.0 - dash
    return f"""
  <g>
    <circle cx="{cx}" cy="{cy}" r="{radius}" fill="{t.tile_bg}" stroke="{t.track_bg}" stroke-width="4" />
    <circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" stroke="{stroke_color}" stroke-width="4"
            stroke-linecap="round" pathLength="100" stroke-dasharray="{dash:.1f} {gap:.1f}"
            transform="rotate(-90 {cx} {cy})" />
    <text x="{cx}" y="{cy + 1}" text-anchor="middle" class="f-mono" font-size="11.5" font-weight="700" fill="{t.ink_hi}">{esc(value_label)}</text>
    <text x="{cx}" y="{cy + 13}" text-anchor="middle" class="f-mono" font-size="7.5" font-weight="600" fill="{t.ink_muted}" letter-spacing="0.06em">{esc(sub_label)}</text>
  </g>"""


def pill_tag(x: float, y: float, w: float, h: float, text: str, bg: str, border: str, fg: str, font_size: float = 10.0) -> str:
    return f"""
  <g>
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2:.1f}" fill="{bg}" stroke="{border}" stroke-width="1" />
    <text x="{x + w / 2:.1f}" y="{y + h / 2 + font_size * 0.35:.1f}" text-anchor="middle" class="f-mono" font-size="{font_size}" font-weight="600" fill="{fg}">{esc(text)}</text>
  </g>"""


def wrap_svg(width: int, height: int, title: str, desc: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-label="{esc(title)}">\n'
        f"  <title>{esc(title)}</title>\n"
        f"  <desc>{esc(desc)}</desc>"
        f"{body}\n"
        f"</svg>\n"
    )
