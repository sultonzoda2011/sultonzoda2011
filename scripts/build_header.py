"""Builds assets/header-dark.svg and assets/header-light.svg. Run: python3 scripts/build_header.py"""
import sys, pathlib
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "assets"); out.mkdir(parents=True, exist_ok=True)
T = {
 'dark': dict(bg='#0d1117', border='#21262d', dots='#30363d', g1='#0ea5e9', g1o='.22', g2='#6366f1', g2o='.20',
   name='#f0f6fc', muted='#7d8590', r1='#38bdf8', r2='#a5b4fc', pill='#22c55e', pillf='.10', pills='.40', pillt='#86efac',
   surf='#0d1117', surf2='#161b22', line='#30363d', web='#38bdf8', mob='#818cf8', db='#22d3ee'),
 'light': dict(bg='#ffffff', border='#d0d7de', dots='#d8dee4', g1='#38bdf8', g1o='.16', g2='#818cf8', g2o='.14',
   name='#1f2328', muted='#59636e', r1='#0284c7', r2='#6366f1', pill='#16a34a', pillf='.10', pills='.45', pillt='#15803d',
   surf='#ffffff', surf2='#f6f8fa', line='#d0d7de', web='#0284c7', mob='#6366f1', db='#0891b2'),
}
SVG = '''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="360" viewBox="0 0 900 360" role="img" aria-labelledby="title desc">
  <title id="title">Sultonzoda Abdulloh — Software Engineer</title>
  <desc id="desc">Software engineer building web apps, mobile apps and backends. Available for new projects.</desc>
  <defs>
    <linearGradient id="role" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{r1}"/><stop offset="1" stop-color="{r2}"/>
    </linearGradient>
    <radialGradient id="glow1" cx="0.74" cy="0.30" r="0.50">
      <stop offset="0" stop-color="{g1}" stop-opacity="{g1o}"/><stop offset="1" stop-color="{g1}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2" cx="0.96" cy="1" r="0.45">
      <stop offset="0" stop-color="{g2}" stop-opacity="{g2o}"/><stop offset="1" stop-color="{g2}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.4" fill="{dots}"/>
    </pattern>
    <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0.38" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/>
    </linearGradient>
    <mask id="dotsMask"><rect width="900" height="360" fill="url(#fade)"/></mask>
    <clipPath id="card"><rect width="900" height="360" rx="20"/></clipPath>
  </defs>
  <style>
    .sans {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Roboto, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace; }}
    .flow {{ stroke-dasharray: 4 8; animation: flow 1.4s linear infinite; }}
    .pulse {{ transform-box: fill-box; transform-origin: center; animation: pulse 2.2s ease-out infinite; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -24; }} }}
    @keyframes pulse {{ 0% {{ transform: scale(1); opacity: .55; }} 100% {{ transform: scale(2.8); opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .flow, .pulse {{ animation: none; }} }}
  </style>

  <g clip-path="url(#card)">
    <rect width="900" height="360" fill="{bg}"/>
    <rect width="900" height="360" fill="url(#dots)" mask="url(#dotsMask)"/>
    <rect width="900" height="360" fill="url(#glow1)"/>
    <rect width="900" height="360" fill="url(#glow2)"/>
  </g>
  <rect x="0.5" y="0.5" width="899" height="359" rx="19.5" fill="none" stroke="{border}"/>

  <!-- status -->
  <rect x="46" y="38" width="272" height="34" rx="17" fill="{pill}" fill-opacity="{pillf}" stroke="{pill}" stroke-opacity="{pills}"/>
  <circle class="pulse" cx="67" cy="55" r="5" fill="{pill}"/>
  <circle cx="67" cy="55" r="5" fill="{pill}"/>
  <text class="sans" x="82" y="61" font-size="16" font-weight="600" fill="{pillt}">Available for new projects</text>

  <!-- name and role -->
  <text class="sans" x="42" y="158" font-size="78" font-weight="800" letter-spacing="-2" fill="{name}">Sultonzoda</text>
  <text class="sans" x="42" y="238" font-size="78" font-weight="800" letter-spacing="-2" fill="{name}">Abdulloh</text>
  <text class="sans" x="46" y="292" font-size="32" font-weight="700" fill="url(#role)">Software Engineer</text>
  <text class="mono" x="47" y="326" font-size="15" letter-spacing="2" fill="{muted}">WEB · MOBILE · BACKEND · AI</text>

  <!-- system sketch: web app, mobile app, api + database -->
  <g fill="none" stroke-width="2">
    <path class="flow" d="M640 190 V232" stroke="{web}"/>
    <path class="flow" d="M692 272 H756" stroke="{mob}"/>
  </g>

  <g>
    <rect x="566" y="52" width="230" height="138" rx="12" fill="{surf}" fill-opacity=".85" stroke="{web}" stroke-opacity=".6" stroke-width="1.5"/>
    <path d="M566 80 H796" stroke="{line}"/>
    <circle cx="584" cy="66" r="4" fill="{line}"/><circle cx="598" cy="66" r="4" fill="{line}"/><circle cx="612" cy="66" r="4" fill="{line}"/>
    <text class="mono" x="681" y="70" font-size="11" text-anchor="middle" fill="{muted}">dashboard</text>
    <rect x="584" y="96" width="92" height="10" rx="5" fill="{web}" fill-opacity=".75"/>
    <rect x="584" y="116" width="176" height="8" rx="4" fill="{line}"/>
    <rect x="584" y="132" width="132" height="8" rx="4" fill="{line}"/>
    <rect x="584" y="152" width="52" height="24" rx="6" fill="{surf2}" stroke="{line}"/>
    <rect x="644" y="152" width="52" height="24" rx="6" fill="{surf2}" stroke="{line}"/>
    <rect x="704" y="152" width="52" height="24" rx="6" fill="{surf2}" stroke="{line}"/>
  </g>

  <g>
    <path d="M588 244 V300 A52 12 0 0 0 692 300 V244" fill="{surf}" stroke="{db}" stroke-opacity=".7" stroke-width="1.5"/>
    <path d="M588 272 A52 12 0 0 0 692 272" fill="none" stroke="{db}" stroke-opacity=".45" stroke-width="1.5"/>
    <ellipse cx="640" cy="244" rx="52" ry="12" fill="{surf2}" stroke="{db}" stroke-opacity=".7" stroke-width="1.5"/>
    <text class="mono" x="640" y="336" font-size="11" text-anchor="middle" fill="{muted}">api · database</text>
  </g>

  <g>
    <rect x="758" y="150" width="96" height="176" rx="18" fill="{surf}" stroke="{mob}" stroke-opacity=".7" stroke-width="1.5"/>
    <rect x="790" y="160" width="32" height="6" rx="3" fill="{line}"/>
    <rect x="772" y="182" width="56" height="9" rx="4.5" fill="{mob}" fill-opacity=".75"/>
    <rect x="772" y="202" width="68" height="28" rx="7" fill="{surf2}" stroke="{line}"/>
    <rect x="772" y="238" width="68" height="28" rx="7" fill="{surf2}" stroke="{line}"/>
    <rect x="772" y="274" width="68" height="28" rx="7" fill="{surf2}" stroke="{line}"/>
    <rect x="790" y="312" width="32" height="4" rx="2" fill="{line}"/>
  </g>
</svg>
'''
for name, t in T.items():
    (out / f'header-{name}.svg').write_text(SVG.format(**t))
print('ok')
