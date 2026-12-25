"""Generate Neon Void (Linear x x.ai) futuristic 3D SVG assets for ShresthSingh01.

Produces both dark (`-dark.svg`) and light (`-light.svg`) adaptive variants
from a single source of truth using only the Python standard library.
"""

from __future__ import annotations

import base64
import json
import math
import random
from pathlib import Path
from typing import Iterable

OUT_DIR = Path(__file__).resolve().parent
STATS_PATH = OUT_DIR / "stats.json"
AVATAR_WEBP_OR_JPG = OUT_DIR / "avatar_embed.jpg"
AVATAR_PNG = OUT_DIR / "avatar.png"

SANS = "'Segoe UI', 'Inter', system-ui, -apple-system, BlinkMacSystemFont, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Code', 'SFMono-Regular', Consolas, monospace"

THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "bg": "#06080f",
        "bg_deep": "#04050a",
        "surface": "#0d1324",
        "surface_alt": "#111930",
        "border": "#1e2a4a",
        "border_bright": "#2e416e",
        "grid": "#131e38",
        "grid_bright": "#1d2f54",
        "text": "#f8fafc",
        "text_sec": "#cbd5e1",
        "text_muted": "#94a3b8",
        "cyan": "#00e5ff",
        "cyan_mid": "#06b6d4",
        "cyan_deep": "#0e7490",
        "violet": "#8b5cf6",
        "violet_hot": "#a78bfa",
        "violet_deep": "#5b21b6",
        "magenta": "#ec4899",
        "pill_bg": "#090e1b",
        "glow_cyan": "0.24",
        "glow_violet": "0.22",
        "glow_magenta": "0.14",
        "face_top": "#1c2848",
        "face_left": "#111930",
        "face_right": "#0a0f1d",
        "shadow": "#000000",
        "shadow_op": "0.65",
    },
    "light": {
        "bg": "#f4f7fc",
        "bg_deep": "#e9eff9",
        "surface": "#ffffff",
        "surface_alt": "#f0f4fb",
        "border": "#cfd9ec",
        "border_bright": "#aebfdd",
        "grid": "#dce5f3",
        "grid_bright": "#c2d1e8",
        "text": "#0b1220",
        "text_sec": "#334155",
        "text_muted": "#475569",
        "cyan": "#0284c7",
        "cyan_mid": "#0369a1",
        "cyan_deep": "#075985",
        "violet": "#7c3aed",
        "violet_hot": "#6d28d9",
        "violet_deep": "#4c1d95",
        "magenta": "#db2777",
        "pill_bg": "#f1f5fb",
        "glow_cyan": "0.16",
        "glow_violet": "0.14",
        "glow_magenta": "0.08",
        "face_top": "#ffffff",
        "face_left": "#e2e8f5",
        "face_right": "#cbd5ea",
        "shadow": "#334155",
        "shadow_op": "0.18",
    },
}

LANG_COLORS = {
    "Python": "#00e5ff",
    "TypeScript": "#8b5cf6",
    "JavaScript": "#f59e0b",
    "C": "#60a5fa",
    "HTML": "#ec4899",
    "CSS": "#a78bfa",
    "Go": "#22d3ee",
}


def load_stats() -> dict:
    if STATS_PATH.exists():
        return json.loads(STATS_PATH.read_text(encoding="utf-8"))
    return {
        "login": "ShresthSingh01",
        "public_repos": 20,
        "followers": 9,
        "following": 11,
        "total_stars": 7,
        "total_forks": 3,
        "languages": [{"name": "Python", "count": 8}, {"name": "TypeScript", "count": 5}],
        "featured": [],
    }


def load_avatar_data_uri() -> str | None:
    if AVATAR_WEBP_OR_JPG.exists():
        raw = AVATAR_WEBP_OR_JPG.read_bytes()
        return f"data:image/jpeg;base64,{base64.b64encode(raw).decode('ascii')}"
    if AVATAR_PNG.exists():
        raw = AVATAR_PNG.read_bytes()
        return f"data:image/png;base64,{base64.b64encode(raw).decode('ascii')}"
    return None


def xml_esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def svg_wrap(w: int, h: int, title: str, defs: str, styles: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" role="img" aria-label="{xml_esc(title)}">\n'
        f"<title>{xml_esc(title)}</title>\n"
        f"<defs>\n{defs}\n</defs>\n"
        f"<style>\n{styles}\n</style>\n"
        f"{body}\n</svg>\n"
    )


ISO_DX = 0.8660254
ISO_DY = 0.44


def iso_pt(x: float, y: float, z: float, ox: float, oy: float, sc: float) -> tuple[float, float]:
    return round(ox + (x - y) * ISO_DX * sc, 2), round(oy + (x + y) * ISO_DY * sc - z * sc, 2)


def pts(points: Iterable[tuple[float, float]]) -> str:
    return " ".join(f"{x:.2f},{y:.2f}" for x, y in points)


def iso_box(
    x: float,
    y: float,
    z: float,
    bw: float,
    bd: float,
    bh: float,
    ox: float,
    oy: float,
    sc: float,
    top_f: str,
    left_f: str,
    right_f: str,
    stroke: str = "none",
    sw: float = 0.6,
    extra_cls: str = "",
    extra_style: str = "",
) -> str:
    p000 = iso_pt(x, y, z, ox, oy, sc)
    p100 = iso_pt(x + bw, y, z, ox, oy, sc)
    p010 = iso_pt(x, y + bd, z, ox, oy, sc)
    p110 = iso_pt(x + bw, y + bd, z, ox, oy, sc)
    p001 = iso_pt(x, y, z + bh, ox, oy, sc)
    p101 = iso_pt(x + bw, y, z + bh, ox, oy, sc)
    p011 = iso_pt(x, y + bd, z + bh, ox, oy, sc)
    p111 = iso_pt(x + bw, y + bd, z + bh, ox, oy, sc)
    cls_a = f' class="{extra_cls}"' if extra_cls else ""
    sty_a = f' style="{extra_style}"' if extra_style else ""
    return (
        f'<g{cls_a}{sty_a}>'
        f'<polygon points="{pts([p011, p111, p110, p010])}" fill="{left_f}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
        f'<polygon points="{pts([p111, p101, p100, p110])}" fill="{right_f}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
        f'<polygon points="{pts([p001, p101, p111, p011])}" fill="{top_f}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
        f'</g>'
    )


def build_hero(t: dict[str, str], avatar_uri: str | None) -> str:
    w, h = 1200, 440
    ax, ay, ar = 935, 220, 118

    # Perspective horizon grid at bottom
    grid_lines = []
    horizon_y = 268
    vx = 600
    for i in range(-12, 13):
        bx = vx + i * 115
        grid_lines.append(
            f'<line x1="{vx}" y1="{horizon_y}" x2="{bx}" y2="{h}" stroke="{t["grid_bright"]}" stroke-width="1" opacity="0.65"/>'
        )
    for j in range(1, 8):
        frac = (j / 7.0) ** 1.7
        gy = horizon_y + frac * (h - horizon_y)
        grid_lines.append(
            f'<line x1="0" y1="{gy:.1f}" x2="{w}" y2="{gy:.1f}" stroke="{t["grid"]}" stroke-width="1" opacity="{0.25 + frac * 0.55:.2f}"/>'
        )

    # Drifting starfield particles
    rng = random.Random(42)
    stars = []
    for i in range(28):
        sx = rng.randint(40, w - 40)
        sy = rng.randint(25, 285)
        sr = round(rng.uniform(1.0, 2.3), 1)
        col = t["cyan"] if i % 3 == 0 else (t["violet_hot"] if i % 3 == 1 else t["text"])
        dur = round(rng.uniform(3.2, 6.8), 1)
        beg = round(rng.uniform(0.0, 4.0), 1)
        stars.append(
            f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="{col}" opacity="0.25">'
            f'<animate attributeName="opacity" values="0.15;0.9;0.15" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
            f'</circle>'
        )

    # Avatar content inside circular HUD
    if avatar_uri:
        avatar_inner = (
            f'<circle cx="{ax}" cy="{ay}" r="{ar}" fill="{t["surface"]}"/>'
            f'<image href="{avatar_uri}" x="{ax - ar}" y="{ay - ar}" width="{ar * 2}" height="{ar * 2}" '
            f'preserveAspectRatio="xMidYMid slice" clip-path="url(#avatarClip)"/>'
        )
    else:
        # Clean holographic fallback monogram if avatar image missing
        avatar_inner = (
            f'<circle cx="{ax}" cy="{ay}" r="{ar}" fill="url(#holoGrad)"/>'
            f'<text x="{ax}" y="{ay + 22}" font-family="{SANS}" font-size="68" font-weight="800" '
            f'fill="{t["text"]}" text-anchor="middle">SS</text>'
        )

    defs = f"""
  <linearGradient id="hBg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['bg']}"/>
    <stop offset="100%" stop-color="{t['bg_deep']}"/>
  </linearGradient>
  <linearGradient id="rimBorder" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0.85"/>
    <stop offset="50%" stop-color="{t['violet']}" stop-opacity="0.75"/>
    <stop offset="100%" stop-color="{t['magenta']}" stop-opacity="0.75"/>
  </linearGradient>
  <radialGradient id="glowC" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="{t['glow_cyan']}"/>
    <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glowV" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="{t['violet']}" stop-opacity="{t['glow_violet']}"/>
    <stop offset="100%" stop-color="{t['violet']}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glowM" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="{t['magenta']}" stop-opacity="{t['glow_magenta']}"/>
    <stop offset="100%" stop-color="{t['magenta']}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="horizonFade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{t['bg']}" stop-opacity="1"/>
    <stop offset="35%" stop-color="{t['bg']}" stop-opacity="0.15"/>
    <stop offset="100%" stop-color="{t['bg_deep']}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="holoGrad" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['cyan_deep']}"/>
    <stop offset="100%" stop-color="{t['violet_deep']}"/>
  </linearGradient>
  <clipPath id="heroCard">
    <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="20"/>
  </clipPath>
  <clipPath id="avatarClip">
    <circle cx="{ax}" cy="{ay}" r="{ar}"/>
  </clipPath>
"""

    styles = f"""
  .name {{ font-family: {SANS}; font-size: 64px; font-weight: 800; fill: {t['text']}; letter-spacing: -1.8px; }}
  .handle {{ font-family: {MONO}; font-size: 16px; font-weight: 600; fill: {t['cyan']}; letter-spacing: 0.6px; }}
  .bio {{ font-family: {SANS}; font-size: 19px; font-weight: 500; fill: {t['text_sec']}; }}
  .meta {{ font-family: {MONO}; font-size: 12.5px; fill: {t['text_muted']}; letter-spacing: 0.7px; }}
  .role {{ font-family: {MONO}; font-size: 16.5px; font-weight: 600; fill: {t['text']}; opacity: 0; }}
  .r1 {{ animation: cycle 12s cubic-bezier(0.22,1,0.36,1) 0s infinite; }}
  .r2 {{ animation: cycle 12s cubic-bezier(0.22,1,0.36,1) 3s infinite; }}
  .r3 {{ animation: cycle 12s cubic-bezier(0.22,1,0.36,1) 6s infinite; }}
  .r4 {{ animation: cycle 12s cubic-bezier(0.22,1,0.36,1) 9s infinite; }}
  @keyframes cycle {{
    0%, 2% {{ opacity: 0; transform: translateY(8px); }}
    6%, 21% {{ opacity: 1; transform: translateY(0); }}
    25%, 100% {{ opacity: 0; transform: translateY(-8px); }}
  }}
  .spin-cw {{ transform-origin: {ax}px {ay}px; animation: rotCW 26s linear infinite; }}
  .spin-ccw {{ transform-origin: {ax}px {ay}px; animation: rotCCW 18s linear infinite; }}
  @keyframes rotCW {{ to {{ transform: rotate(360deg); }} }}
  @keyframes rotCCW {{ to {{ transform: rotate(-360deg); }} }}
  .av-bob {{ animation: avFloat 5.6s ease-in-out infinite; }}
  @keyframes avFloat {{
    0%, 100% {{ transform: translateY(0px); }}
    50% {{ transform: translateY(-8px); }}
  }}
  .blink-dot {{ animation: dotP 2s ease-in-out infinite; }}
  @keyframes dotP {{
    0%, 100% {{ opacity: 1; }}
    50% {{ opacity: 0.3; }}
  }}
  .chip-label {{ font-family: {MONO}; font-size: 11px; font-weight: 700; fill: {t['cyan']}; letter-spacing: 0.8px; text-anchor: middle; }}
  .chip-label-v {{ font-family: {MONO}; font-size: 11px; font-weight: 700; fill: {t['violet_hot']}; letter-spacing: 0.8px; text-anchor: middle; }}
"""

    body = f"""
<g clip-path="url(#heroCard)">
  <rect width="{w}" height="{h}" fill="url(#hBg)"/>

  <!-- Atmospheric neon aurora pools -->
  <ellipse cx="220" cy="110" rx="340" ry="220" fill="url(#glowV)"/>
  <ellipse cx="940" cy="215" rx="300" ry="230" fill="url(#glowC)"/>
  <ellipse cx="760" cy="360" rx="280" ry="150" fill="url(#glowM)"/>

  <!-- Animated starfield -->
  {"".join(stars)}

  <!-- 3D perspective horizon grid -->
  <g>{"".join(grid_lines)}</g>
  <rect x="0" y="{horizon_y}" width="{w}" height="48" fill="url(#horizonFade)"/>
  <line x1="0" y1="{horizon_y}" x2="{w}" y2="{horizon_y}" stroke="url(#rimBorder)" stroke-width="1.2" opacity="0.55"/>

  <!-- Custom 3D Avatar inside animated Holographic HUD Rings -->
  <g class="av-bob">
    <!-- Outer dashed telemetry ring -->
    <circle cx="{ax}" cy="{ay}" r="{ar + 42}" fill="none" stroke="{t['violet']}" stroke-width="1.4" stroke-dasharray="14 10 4 10" opacity="0.7" class="spin-cw"/>
    <!-- Middle cyan segmented arc ring -->
    <circle cx="{ax}" cy="{ay}" r="{ar + 24}" fill="none" stroke="{t['cyan']}" stroke-width="2" stroke-dasharray="62 28 18 28" opacity="0.85" class="spin-ccw"/>
    <!-- Subtle solid halo ring -->
    <circle cx="{ax}" cy="{ay}" r="{ar + 8}" fill="none" stroke="url(#rimBorder)" stroke-width="2.6"/>

    <!-- Orbiting satellite node dots -->
    <g class="spin-cw">
      <circle cx="{ax}" cy="{ay - ar - 42}" r="4.5" fill="{t['cyan']}"/>
      <circle cx="{ax + ar + 42}" cy="{ay}" r="3.5" fill="{t['magenta']}"/>
    </g>

    <!-- Avatar portrait -->
    {avatar_inner}

    <!-- Subtle inner specular ring -->
    <circle cx="{ax}" cy="{ay}" r="{ar}" fill="none" stroke="url(#rimBorder)" stroke-width="2"/>

    <!-- Floating HUD status pills flanking avatar -->
    <rect x="{ax - 178}" y="{ay + 82}" width="112" height="26" rx="13" fill="{t['surface']}" stroke="{t['cyan']}" stroke-width="1"/>
    <text x="{ax - 122}" y="{ay + 99}" class="chip-label">GEN-AI BUILDER</text>

    <rect x="{ax + 68}" y="{ay - 108}" width="110" height="26" rx="13" fill="{t['surface']}" stroke="{t['violet']}" stroke-width="1"/>
    <text x="{ax + 123}" y="{ay - 91}" class="chip-label-v">ONLINE · IST</text>
  </g>

  <!-- Left Identity Composition -->
  <g transform="translate(64, 0)">
    <text x="0" y="156" class="name">Shresth Singh</text>
    <text x="2" y="192" class="handle">@ShresthSingh01</text>

    <line x1="2" y1="216" x2="86" y2="216" stroke="{t['cyan']}" stroke-width="2.5" stroke-linecap="round"/>
    <line x1="94" y1="216" x2="146" y2="216" stroke="{t['violet']}" stroke-width="2.5" stroke-linecap="round"/>

    <text x="2" y="252" class="bio">Engineering student turning ideas into working AI prototypes.</text>

    <!-- Animated role HUD slot -->
    <rect x="0" y="276" width="420" height="46" rx="11" fill="{t['pill_bg']}" stroke="{t['border_bright']}" stroke-width="1.2"/>
    <circle cx="22" cy="299" r="4.5" fill="{t['cyan']}" class="blink-dot"/>
    <text x="38" y="305" font-family="{MONO}" font-size="15" font-weight="700" fill="{t['violet_hot']}">&gt;</text>
    <g transform="translate(56, 305)">
      <text x="0" y="0" class="role r1">Technologist</text>
      <text x="0" y="0" class="role r2">VibeCoding</text>
      <text x="0" y="0" class="role r3">Hackathons</text>
      <text x="0" y="0" class="role r4">GenAI &amp; Agentic Workflows</text>
    </g>

    <!-- Bottom telemetry line -->
    <g transform="translate(2, 366)">
      <path d="M7 0C3.13 0 0 3.13 0 7c0 5.25 7 11 7 11s7-5.75 7-11c0-3.87-3.13-7-7-7zm0 9.5a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z" fill="{t['cyan']}" transform="translate(0,-11) scale(0.8)"/>
      <text x="20" y="0" class="meta">INDIA  ·  OPEN FOR HACKATHONS &amp; OPEN-SOURCE COLLABORATION</text>
    </g>
  </g>

  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="20" fill="none" stroke="url(#rimBorder)" stroke-width="1.5"/>
</g>
"""
    return svg_wrap(w, h, "Shresth Singh - Neon Void 3D Futuristic Hero", defs, styles, body)


def build_quotes(t: dict[str, str]) -> str:
    w, h = 1200, 240
    rotating = [
        ("First, solve the problem.", "Then, write the code.", "— John Johnson"),
        ("Make it work, make it right,", "make it fast.", "— Kent Beck"),
        ("Simplicity is the soul", "of efficiency.", "— Austin Freeman"),
        ("The best way to predict the", "future is to build it.", "— Alan Kay"),
    ]
    defs = f"""
  <linearGradient id="qBg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['bg']}"/>
    <stop offset="100%" stop-color="{t['bg_deep']}"/>
  </linearGradient>
  <linearGradient id="qRim" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0.75"/>
    <stop offset="100%" stop-color="{t['violet']}" stop-opacity="0.75"/>
  </linearGradient>
  <radialGradient id="qGlow" cx="25%" cy="50%" r="55%">
    <stop offset="0%" stop-color="{t['violet']}" stop-opacity="{t['glow_violet']}"/>
    <stop offset="100%" stop-color="{t['violet']}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="qClip">
    <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18"/>
  </clipPath>
"""
    styles = f"""
  .q-mark {{ font-family: Georgia, serif; font-size: 78px; font-weight: 700; fill: {t['cyan']}; opacity: 0.45; }}
  .q-main {{ font-family: {SANS}; font-size: 20px; font-weight: 600; font-style: italic; fill: {t['text']}; }}
  .q-sub {{ font-family: {MONO}; font-size: 12px; font-weight: 600; fill: {t['cyan']}; letter-spacing: 0.8px; }}
  .term-head {{ font-family: {MONO}; font-size: 12px; font-weight: 600; fill: {t['text_muted']}; letter-spacing: 0.6px; }}
  .term-q {{ font-family: {MONO}; font-size: 15.5px; font-weight: 500; fill: {t['text']}; }}
  .term-auth {{ font-family: {MONO}; font-size: 12.5px; fill: {t['violet_hot']}; }}
  .tq {{ opacity: 0; }}
  .tq-0 {{ animation: qCycle 20s ease-in-out 0s infinite; }}
  .tq-1 {{ animation: qCycle 20s ease-in-out 5s infinite; }}
  .tq-2 {{ animation: qCycle 20s ease-in-out 10s infinite; }}
  .tq-3 {{ animation: qCycle 20s ease-in-out 15s infinite; }}
  @keyframes qCycle {{
    0%, 2% {{ opacity: 0; transform: translateY(10px); }}
    6%, 21% {{ opacity: 1; transform: translateY(0px); }}
    25%, 100% {{ opacity: 0; transform: translateY(-10px); }}
  }}
  .cursor {{ animation: curBlink 1.1s steps(2, start) infinite; }}
  @keyframes curBlink {{ to {{ opacity: 0; }} }}
  .scan {{ animation: scanX 5.5s ease-in-out infinite; }}
  @keyframes scanX {{
    0%, 100% {{ transform: translateX(0px); opacity: 0.3; }}
    50% {{ transform: translateX(460px); opacity: 0.95; }}
  }}
"""

    term_items = []
    for idx, (l1, l2, auth) in enumerate(rotating):
        term_items.append(
            f'<g class="tq tq-{idx}">'
            f'<text x="726" y="122" class="term-q">&#8220;{xml_esc(l1)}</text>'
            f'<text x="726" y="148" class="term-q">{xml_esc(l2)}&#8221;</text>'
            f'<text x="726" y="180" class="term-auth">{xml_esc(auth)}</text>'
            f'</g>'
        )

    body = f"""
<g clip-path="url(#qClip)">
  <rect width="{w}" height="{h}" fill="url(#qBg)"/>
  <rect width="{w}" height="{h}" fill="url(#qGlow)"/>

  <!-- Left Panel: Signature Quote Monolith -->
  <rect x="28" y="28" width="640" height="184" rx="14" fill="{t['surface']}" stroke="url(#qRim)" stroke-width="1.3"/>
  <line x1="56" y1="28" x2="180" y2="28" stroke="{t['cyan']}" stroke-width="2.5" class="scan"/>
  <text x="54" y="102" class="q-mark">&#8220;</text>
  <text x="108" y="102" class="q-main">Frenzy, suspicion, chaos, danger...</text>
  <text x="108" y="132" class="q-main">they&apos;re all just part of the job description.</text>
  <line x1="108" y1="158" x2="220" y2="158" stroke="{t['violet']}" stroke-width="1.8" stroke-linecap="round"/>
  <text x="108" y="182" class="q-sub">ASK ME ABOUT THIS  ·  SIGNATURE QUOTE</text>

  <!-- Right Panel: Rotating Terminal Quote Feed -->
  <rect x="692" y="28" width="480" height="184" rx="14" fill="{t['pill_bg']}" stroke="{t['border_bright']}" stroke-width="1.3"/>
  <!-- Window chrome bar -->
  <circle cx="718" cy="54" r="4.5" fill="{t['magenta']}"/>
  <circle cx="736" cy="54" r="4.5" fill="#f59e0b"/>
  <circle cx="754" cy="54" r="4.5" fill="{t['cyan']}"/>
  <text x="778" y="58" class="term-head">quotes.stream — rotating feed</text>
  <line x1="692" y1="74" x2="1172" y2="74" stroke="{t['border']}" stroke-width="1"/>
  <text x="710" y="122" font-family="{MONO}" font-size="15" font-weight="700" fill="{t['cyan']}">$</text>
  {"".join(term_items)}
  <rect x="726" y="192" width="9" height="3" rx="1" fill="{t['cyan']}" class="cursor"/>

  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="{t['border']}" stroke-width="1.3"/>
</g>
"""
    return svg_wrap(w, h, "Signature Quote and Rotating Terminal Quote Feed", defs, styles, body)


def _icon(kind: str, col: str) -> str:
    if kind == "pin":
        return f'<g fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-5.6-7-11a7 7 0 0 1 14 0c0 5.4-7 11-7 11z"/><circle cx="12" cy="10" r="2.6"/></g>'
    if kind == "cpu":
        return f'<g fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/></g>'
    if kind == "users":
        return f'<g fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="8.5" cy="8.5" r="3"/><circle cx="16.5" cy="9.5" r="2.5"/><path d="M3 19c0-3 2.5-5 5.5-5s5.5 2 5.5 5M14.5 19c0-2.2 1.7-3.8 4-3.8 1.2 0 2.3.5 2.8 1.4"/></g>'
    if kind == "mail":
        return f'<g fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 7l8.5 6 8.5-6"/></g>'
    return ""


def build_about(t: dict[str, str]) -> str:
    w, h = 1200, 290
    cards = [
        (36, "Based In", ["India", "Turning raw ideas into", "working AI prototypes"], "pin", t["cyan"], "ab-a"),
        (324, "Currently Learning", ["Agentic AI workflows", "Core ML concepts", "Applied GenAI systems"], "cpu", t["violet_hot"], "ab-b"),
        (612, "Collaborating On", ["GenAI & LLM-based apps", "AI dashboards & tools", "Hackathons & open-source"], "users", t["magenta"], "ab-c"),
        (900, "Direct Contact", ["shresthsingh112233", "@gmail.com", "User-first AI ideas"], "mail", t["cyan"], "ab-d"),
    ]
    defs = f"""
  <linearGradient id="abBg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['bg']}"/>
    <stop offset="100%" stop-color="{t['bg_deep']}"/>
  </linearGradient>
  <clipPath id="abClip">
    <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18"/>
  </clipPath>
"""
    styles = f"""
  .ab-head {{ font-family: {SANS}; font-size: 24px; font-weight: 700; fill: {t['text']}; letter-spacing: -0.3px; }}
  .ab-sub {{ font-family: {SANS}; font-size: 14.5px; fill: {t['text_muted']}; }}
  .ct {{ font-family: {SANS}; font-size: 15.5px; font-weight: 700; fill: {t['text']}; }}
  .cb {{ font-family: {SANS}; font-size: 13.5px; fill: {t['text_sec']}; }}
  .ab-a {{ animation: abBob 6.8s ease-in-out 0s infinite; }}
  .ab-b {{ animation: abBob 6.8s ease-in-out -1.7s infinite; }}
  .ab-c {{ animation: abBob 6.8s ease-in-out -3.4s infinite; }}
  .ab-d {{ animation: abBob 6.8s ease-in-out -5.1s infinite; }}
  @keyframes abBob {{
    0%, 100% {{ transform: translateY(0); }}
    50% {{ transform: translateY(-4px); }}
  }}
"""
    card_svgs = []
    for cx, title, lines, icon, accent, cls in cards:
        cw, ch, cy = 264, 152, 102
        line_xml = "\n".join(
            f'<text x="{cx + 22}" y="{cy + 88 + i * 21}" class="cb">{xml_esc(ln)}</text>'
            for i, ln in enumerate(lines)
        )
        card_svgs.append(
            f'<g class="{cls}">'
            f'<rect x="{cx + 4}" y="{cy + 6}" width="{cw}" height="{ch}" rx="12" fill="{t["shadow"]}" opacity="{t["shadow_op"]}"/>'
            f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="12" fill="{t["surface"]}" stroke="{t["border_bright"]}" stroke-width="1.2"/>'
            f'<rect x="{cx + 20}" y="{cy + 18}" width="36" height="36" rx="9" fill="{t["pill_bg"]}" stroke="{accent}" stroke-width="1"/>'
            f'<g transform="translate({cx + 26}, {cy + 24})">{_icon(icon, accent)}</g>'
            f'<text x="{cx + 68}" y="{cy + 42}" class="ct">{xml_esc(title)}</text>'
            f'<line x1="{cx + 20}" y1="{cy + 64}" x2="{cx + cw - 20}" y2="{cy + 64}" stroke="{t["border"]}" stroke-width="1"/>'
            f'{line_xml}'
            f'</g>'
        )

    body = f"""
<g clip-path="url(#abClip)">
  <rect width="{w}" height="{h}" fill="url(#abBg)"/>
  <text x="36" y="46" class="ab-head">About &amp; Collaboration</text>
  <text x="36" y="72" class="ab-sub">Exploring how Generative AI + Agentic workflows solve real-world problems — even with beginner-level tools.</text>
  {"".join(card_svgs)}
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="{t['border']}" stroke-width="1.3"/>
</g>
"""
    return svg_wrap(w, h, "About and Collaboration Matrix", defs, styles, body)


def build_tech_stack(t: dict[str, str]) -> str:
    w, h = 1200, 430
    tiers = [
        ("Languages", t["cyan"], ["C", "C++", "Go", "Python", "HTML5", "CSS3"]),
        ("Frontend & Tools", t["violet_hot"], ["React", "Vite", "VS Code", "Git"]),
        ("Backend & API", t["magenta"], ["FastAPI", "GraphQL", "Flask", "Node.js"]),
        ("Databases", t["cyan"], ["MySQL", "MongoDB", "Supabase"]),
        ("Cloud & AI", t["violet_hot"], ["Google Cloud", "Hugging Face", "AWS"]),
    ]
    defs = f"""
  <linearGradient id="tsBg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['bg']}"/>
    <stop offset="100%" stop-color="{t['bg_deep']}"/>
  </linearGradient>
  <radialGradient id="tsOrb" cx="85%" cy="52%" r="40%">
    <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="{t['glow_cyan']}"/>
    <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="tsClip">
    <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18"/>
  </clipPath>
"""
    styles = f"""
  .ts-h {{ font-family: {SANS}; font-size: 24px; font-weight: 700; fill: {t['text']}; letter-spacing: -0.3px; }}
  .ts-s {{ font-family: {SANS}; font-size: 14px; fill: {t['text_muted']}; }}
  .tl {{ font-family: {MONO}; font-size: 12.5px; font-weight: 700; fill: {t['text']}; letter-spacing: 0.4px; }}
  .ch {{ font-family: {SANS}; font-size: 13px; font-weight: 600; fill: {t['text']}; text-anchor: middle; }}
  .row-anim {{ animation: rFloat 6.2s ease-in-out infinite; }}
  .cube-bob {{ animation: cBob 5.0s ease-in-out infinite; }}
  .ring-spin {{ stroke-dasharray: 10 14; animation: rSpin 16s linear infinite; }}
  @keyframes rFloat {{
    0%, 100% {{ transform: translateX(0); }}
    50% {{ transform: translateX(5px); }}
  }}
  @keyframes cBob {{
    0%, 100% {{ transform: translateY(0); }}
    50% {{ transform: translateY(-10px); }}
  }}
  @keyframes rSpin {{ to {{ stroke-dashoffset: -192; }} }}
"""
    rows = []
    for i, (label, accent, items) in enumerate(tiers):
        ry = 94 + i * 64
        chips = []
        cx = 224
        for item in items:
            cw = max(60, len(item) * 8.4 + 26)
            chips.append(
                f'<rect x="{cx}" y="{ry + 11}" width="{cw:.1f}" height="32" rx="8" fill="{t["pill_bg"]}" stroke="{t["border_bright"]}" stroke-width="1"/>'
                f'<circle cx="{cx + 12}" cy="{ry + 27}" r="3" fill="{accent}"/>'
                f'<text x="{cx + cw / 2 + 5:.1f}" y="{ry + 32}" class="ch">{xml_esc(item)}</text>'
            )
            cx += cw + 10
        delay = f"animation-delay: -{i * 0.9:.1f}s;"
        rows.append(
            f'<g class="row-anim" style="{delay}">'
            f'<rect x="36" y="{ry}" width="800" height="54" rx="11" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2"/>'
            f'<circle cx="58" cy="{ry + 27}" r="4.5" fill="{accent}"/>'
            f'<text x="72" y="{ry + 32}" class="tl">{xml_esc(label)}</text>'
            f'{"".join(chips)}'
            f'</g>'
        )

    # Right-side glowing 3D holographic stack core
    ox, oy, sc = 1018, 286, 30
    core = [
        iso_box(-1.5, -1.5, -0.3, 3.0, 3.0, 0.3, ox, oy, sc, t["face_top"], t["face_left"], t["face_right"], t["border_bright"], 0.8),
        iso_box(-1.1, -1.1, 0.05, 2.2, 2.2, 0.44, ox, oy, sc, t["cyan"], t["cyan_mid"], t["cyan_deep"], t["cyan"], 0.5),
        iso_box(-0.92, -0.92, 0.68, 1.84, 1.84, 0.44, ox, oy, sc, t["violet_hot"], t["violet"], t["violet_deep"], t["violet_hot"], 0.5),
        iso_box(-0.74, -0.74, 1.32, 1.48, 1.48, 0.44, ox, oy, sc, t["magenta"], t["violet"], t["violet_deep"], t["magenta"], 0.5),
        iso_box(-0.56, -0.56, 2.02, 1.12, 1.12, 0.72, ox, oy, sc, t["cyan"], t["cyan_mid"], t["violet_deep"], t["cyan"], 0.8, "cube-bob"),
    ]

    body = f"""
<g clip-path="url(#tsClip)">
  <rect width="{w}" height="{h}" fill="url(#tsBg)"/>
  <rect width="{w}" height="{h}" fill="url(#tsOrb)"/>
  <text x="36" y="46" class="ts-h">Tech Stack Architecture</text>
  <text x="36" y="70" class="ts-s">20 tools across systems, web, APIs, databases, cloud, and AI.</text>
  {"".join(rows)}
  <ellipse cx="1018" cy="215" rx="138" ry="48" fill="none" stroke="{t['cyan']}" stroke-width="1.3" opacity="0.55" class="ring-spin" transform="rotate(-14 1018 215)"/>
  {"".join(core)}
  <ellipse cx="1018" cy="245" rx="126" ry="42" fill="none" stroke="{t['violet']}" stroke-width="1.2" opacity="0.45" stroke-dasharray="5 9" transform="rotate(10 1018 245)"/>
  <text x="1018" y="382" font-family="{MONO}" font-size="11.5" fill="{t['text_muted']}" text-anchor="middle" letter-spacing="0.9">5 TIERS · 20 TECHNOLOGIES</text>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="{t['border']}" stroke-width="1.3"/>
</g>
"""
    return svg_wrap(w, h, "Orbital Neon Tech Stack Matrix", defs, styles, body)


def build_telemetry(t: dict[str, str], stats: dict) -> str:
    w, h = 1200, 270
    metrics = [
        ("PUBLIC REPOS", str(stats.get("public_repos", 20)), t["cyan"]),
        ("TOTAL STARS", str(stats.get("total_stars", 7)), t["violet_hot"]),
        ("FOLLOWERS", str(stats.get("followers", 9)), t["magenta"]),
        ("TOTAL FORKS", str(stats.get("total_forks", 3)), t["cyan"]),
    ]
    langs = stats.get("languages", [])[:5]
    total_l = max(1, sum(l["count"] for l in langs))

    defs = f"""
  <linearGradient id="tmBg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['bg']}"/>
    <stop offset="100%" stop-color="{t['bg_deep']}"/>
  </linearGradient>
  <clipPath id="tmClip">
    <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18"/>
  </clipPath>
"""
    styles = f"""
  .tm-h {{ font-family: {SANS}; font-size: 24px; font-weight: 700; fill: {t['text']}; letter-spacing: -0.3px; }}
  .m-lbl {{ font-family: {MONO}; font-size: 11.5px; font-weight: 600; fill: {t['text_muted']}; letter-spacing: 0.8px; }}
  .m-val {{ font-family: {SANS}; font-size: 42px; font-weight: 800; fill: {t['text']}; letter-spacing: -1px; }}
  .l-name {{ font-family: {MONO}; font-size: 12.5px; font-weight: 600; fill: {t['text']}; }}
  .l-pct {{ font-family: {MONO}; font-size: 12px; fill: {t['text_muted']}; text-anchor: end; }}
  .bar-grow {{ transform-box: fill-box; transform-origin: left center; animation: bGrow 1.4s cubic-bezier(0.22,1,0.36,1) both; }}
  @keyframes bGrow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
"""
    m_cards = []
    for i, (lbl, val, acc) in enumerate(metrics):
        mx = 36 + i * 168
        m_cards.append(
            f'<rect x="{mx}" y="94" width="154" height="140" rx="14" fill="{t["surface"]}" stroke="{t["border_bright"]}" stroke-width="1.2"/>'
            f'<circle cx="{mx + 22}" cy="122" r="4" fill="{acc}"/>'
            f'<text x="{mx + 34}" y="126" class="m-lbl">{lbl}</text>'
            f'<text x="{mx + 22}" y="196" class="m-val">{val}</text>'
            f'<line x1="{mx + 22}" y1="214" x2="{mx + 132}" y2="214" stroke="{acc}" stroke-width="2" opacity="0.65" stroke-linecap="round"/>'
        )

    bar_svgs = []
    for i, lang in enumerate(langs):
        name = lang["name"]
        pct = lang["count"] / total_l * 100
        col = LANG_COLORS.get(name, t["cyan"])
        by = 104 + i * 28
        bw = max(14, (pct / 100.0) * 310)
        bar_svgs.append(
            f'<text x="740" y="{by + 11}" class="l-name">{xml_esc(name)}</text>'
            f'<rect x="838" y="{by}" width="310" height="12" rx="6" fill="{t["pill_bg"]}" stroke="{t["border"]}" stroke-width="0.8"/>'
            f'<rect x="838" y="{by}" width="{bw:.1f}" height="12" rx="6" fill="{col}" class="bar-grow" style="animation-delay:{i * 0.12:.2f}s"/>'
            f'<text x="1150" y="{by + 11}" class="l-pct" dx="0">{pct:.0f}%</text>'
        )

    body = f"""
<g clip-path="url(#tmClip)">
  <rect width="{w}" height="{h}" fill="url(#tmBg)"/>
  <text x="36" y="48" class="tm-h">Live GitHub Telemetry</text>
  <text x="740" y="48" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{t['cyan']}" letter-spacing="0.8">TOP LANGUAGES BY REPOSITORY</text>
  {"".join(m_cards)}
  <rect x="716" y="76" width="452" height="164" rx="14" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.2"/>
  {"".join(bar_svgs)}
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="{t['border']}" stroke-width="1.3"/>
</g>
"""
    return svg_wrap(w, h, "Live GitHub Telemetry and Top Languages", defs, styles, body)


def build_repos(t: dict[str, str], stats: dict) -> str:
    w, h = 1200, 290
    repos = stats.get("featured", [])[:4]
    defs = f"""
  <linearGradient id="rpBg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['bg']}"/>
    <stop offset="100%" stop-color="{t['bg_deep']}"/>
  </linearGradient>
  <clipPath id="rpClip">
    <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18"/>
  </clipPath>
"""
    styles = f"""
  .rp-h {{ font-family: {SANS}; font-size: 24px; font-weight: 700; fill: {t['text']}; letter-spacing: -0.3px; }}
  .rn {{ font-family: {SANS}; font-size: 16.5px; font-weight: 700; fill: {t['text']}; }}
  .rd {{ font-family: {SANS}; font-size: 13px; fill: {t['text_sec']}; }}
  .rm {{ font-family: {MONO}; font-size: 12px; fill: {t['text_muted']}; }}
"""
    cards = []
    for i, repo in enumerate(repos):
        col = i % 2
        row = i // 2
        cx = 36 + col * 576
        cy = 76 + row * 98
        lang = repo.get("language") or "Code"
        lcol = LANG_COLORS.get(lang, t["cyan"])
        title = repo.get("short_name") or repo.get("name", "Project")
        desc = repo.get("description") or "Built by ShresthSingh01."
        stars = repo.get("stars", 0)
        forks = repo.get("forks", 0)
        cards.append(
            f'<rect x="{cx}" y="{cy}" width="552" height="82" rx="13" fill="{t["surface"]}" stroke="{t["border_bright"]}" stroke-width="1.2"/>'
            f'<circle cx="{cx + 22}" cy="{cy + 27}" r="4.5" fill="{lcol}"/>'
            f'<text x="{cx + 36}" y="{cy + 32}" class="rn">{xml_esc(title)}</text>'
            f'<text x="{cx + 22}" y="{cy + 58}" class="rd">{xml_esc(desc)}</text>'
            f'<text x="{cx + 530}" y="{cy + 32}" class="rm" text-anchor="end">{xml_esc(lang)}  ·  ★ {stars}  ·  ⑂ {forks}</text>'
        )

    body = f"""
<g clip-path="url(#rpClip)">
  <rect width="{w}" height="{h}" fill="url(#rpBg)"/>
  <text x="36" y="48" class="rp-h">Featured Repositories</text>
  {"".join(cards)}
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="{t['border']}" stroke-width="1.3"/>
</g>
"""
    return svg_wrap(w, h, "Featured Repositories Deck", defs, styles, body)


def build_contrib_3d(t: dict[str, str]) -> str:
    """Instant-loading 3D Isometric Neon Contribution City (upgraded daily by GitHub Action)."""
    w, h = 1200, 320
    ox, oy, sc = 560, 82, 13.5
    rng = random.Random(2026)

    cols, rows = 26, 7
    bars = []
    for x in range(cols):
        for y in range(rows):
            # Organic futuristic wave activity distribution
            wave = (math.sin(x * 0.42 + y * 0.55) + 1.0) * 0.5
            spike = rng.random()
            val = wave * 0.65 + spike * 0.6
            if val < 0.35:
                bh = 0.25
                top_f, left_f, right_f = t["face_top"], t["face_left"], t["face_right"]
            elif val < 0.62:
                bh = 0.9 + rng.random() * 0.6
                top_f, left_f, right_f = t["violet_hot"], t["violet"], t["violet_deep"]
            elif val < 0.85:
                bh = 1.8 + rng.random() * 0.9
                top_f, left_f, right_f = t["cyan"], t["cyan_mid"], t["cyan_deep"]
            else:
                bh = 2.8 + rng.random() * 1.1
                top_f, left_f, right_f = t["magenta"], t["violet"], t["violet_deep"]
            delay = f"animation-delay: -{(x * 0.14 + y * 0.08):.2f}s;"
            cls = "bar-pulse" if bh > 1.7 else ""
            bars.append(
                iso_box(x, y, 0, 0.78, 0.78, bh, ox, oy, sc, top_f, left_f, right_f, t["bg"], 0.45, cls, delay)
            )

    defs = f"""
  <linearGradient id="cBg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['bg']}"/>
    <stop offset="100%" stop-color="{t['bg_deep']}"/>
  </linearGradient>
  <radialGradient id="cGlow" cx="50%" cy="62%" r="45%">
    <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="{t['glow_cyan']}"/>
    <stop offset="100%" stop-color="{t['cyan']}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="cClip">
    <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18"/>
  </clipPath>
"""
    styles = f"""
  .c-h {{ font-family: {SANS}; font-size: 24px; font-weight: 700; fill: {t['text']}; letter-spacing: -0.3px; }}
  .c-s {{ font-family: {MONO}; font-size: 12px; fill: {t['text_muted']}; letter-spacing: 0.6px; }}
  .bar-pulse {{ animation: bPulse 4.6s ease-in-out infinite; }}
  @keyframes bPulse {{
    0%, 100% {{ transform: translateY(0); opacity: 1; }}
    50% {{ transform: translateY(-4px); opacity: 0.88; }}
  }}
"""
    body = f"""
<g clip-path="url(#cClip)">
  <rect width="{w}" height="{h}" fill="url(#cBg)"/>
  <rect width="{w}" height="{h}" fill="url(#cGlow)"/>
  <text x="36" y="48" class="c-h">3D Contribution Landscape</text>
  <text x="1164" y="48" class="c-s" text-anchor="end">ISOMETRIC ACTIVITY MATRIX</text>
  <g transform="translate(38, 12)">{"".join(bars)}</g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="{t['border']}" stroke-width="1.3"/>
</g>
"""
    return svg_wrap(w, h, "3D Isometric Contribution Landscape", defs, styles, body)


def build_footer(t: dict[str, str]) -> str:
    w, h = 1200, 146
    defs = f"""
  <linearGradient id="fBg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{t['bg_deep']}"/>
    <stop offset="100%" stop-color="{t['bg']}"/>
  </linearGradient>
  <linearGradient id="fBeam" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0"/>
    <stop offset="30%" stop-color="{t['cyan']}" stop-opacity="1"/>
    <stop offset="70%" stop-color="{t['violet']}" stop-opacity="1"/>
    <stop offset="100%" stop-color="{t['magenta']}" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="fClip">
    <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18"/>
  </clipPath>
"""
    styles = f"""
  .ft-m {{ font-family: {SANS}; font-size: 17px; font-weight: 700; fill: {t['text']}; text-anchor: middle; }}
  .ft-s {{ font-family: {MONO}; font-size: 12px; fill: {t['text_muted']}; text-anchor: middle; letter-spacing: 0.7px; }}
  .beam {{ stroke-dasharray: 280 920; animation: beamMove 4.6s linear infinite; }}
  @keyframes beamMove {{ to {{ stroke-dashoffset: -1200; }} }}
"""
    body = f"""
<g clip-path="url(#fClip)">
  <rect width="{w}" height="{h}" fill="url(#fBg)"/>
  <line x1="0" y1="24" x2="{w}" y2="24" stroke="{t['border']}" stroke-width="1"/>
  <line x1="0" y1="24" x2="{w}" y2="24" stroke="url(#fBeam)" stroke-width="2.6" class="beam"/>
  <text x="{w / 2}" y="76" class="ft-m">Building real-world GenAI &amp; Agentic prototypes — one commit at a time.</text>
  <text x="{w / 2}" y="106" class="ft-s">GITHUB: SHRESTHSINGH01  ·  LINKEDIN: SHRESTHSINGH29  ·  SHRESTHSINGH112233@GMAIL.COM</text>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="{t['border']}" stroke-width="1.3"/>
</g>
"""
    return svg_wrap(w, h, "Neon Void Futuristic Footer", defs, styles, body)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    stats = load_stats()
    avatar_uri = load_avatar_data_uri()
    print(f"Avatar embedded: {'YES' if avatar_uri else 'NO (using monogram fallback)'}")
    count = 0
    for theme_name, palette in THEMES.items():
        outputs = {
            f"hero-{theme_name}.svg": build_hero(palette, avatar_uri),
            f"quotes-{theme_name}.svg": build_quotes(palette),
            f"about-{theme_name}.svg": build_about(palette),
            f"tech-stack-{theme_name}.svg": build_tech_stack(palette),
            f"telemetry-{theme_name}.svg": build_telemetry(palette, stats),
            f"repos-{theme_name}.svg": build_repos(palette, stats),
            f"contrib-3d-{theme_name}.svg": build_contrib_3d(palette),
            f"footer-{theme_name}.svg": build_footer(palette),
        }
        for name, svg in outputs.items():
            (OUT_DIR / name).write_text(svg, encoding="utf-8")
            count += 1
    print(f"Generated {count} Neon Void SVG assets in {OUT_DIR}")


if __name__ == "__main__":
    main()
