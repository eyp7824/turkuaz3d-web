# -*- coding: utf-8 -*-
"""Site için üretilen SVG görseller (fotoğraf değil, çizim)."""
N="#0b2a5b"; C="#22b8f0"; L="#e8f3ff"
DROP="M32 13C32 13 20 27 20 36a12 12 0 0 0 24 0C44 27 32 13 32 13z"

def _w(inner):
    return f'<svg class="svgic" viewBox="0 0 64 64" role="img" aria-hidden="true"><circle cx="32" cy="32" r="31" fill="{L}"/>{inner}</svg>'

def _s(d,extra=""):  # kontur
    return f'<path d="{d}" fill="none" stroke="{N}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def _f(d,col=C):
    return f'<path d="{d}" fill="{col}"/>'

ICONS={
 "insaat-su-tesisati": _w(f'<rect x="17" y="26" width="22" height="26" rx="2" fill="none" stroke="{N}" stroke-width="3"/><path d="M22 32h4M30 32h4M22 39h4M30 39h4M22 46h4M30 46h4" stroke="{N}" stroke-width="3" stroke-linecap="round"/><path d="M42 20v32M42 20h10M52 20v8" stroke="{N}" stroke-width="3" stroke-linecap="round" fill="none"/>'+_f("M52 31c0 0-3 4-3 6a3 3 0 0 0 6 0c0-2-3-6-3-6z")),
 "acil-su-tesisatcisi": _w(_s("M32 14 52 49H12z")+f'<path d="M32 26v11" stroke="{N}" stroke-width="3.5" stroke-linecap="round"/><circle cx="32" cy="43" r="2.2" fill="{N}"/>'),
 "gider-acma": _w(f'<circle cx="32" cy="30" r="15" fill="none" stroke="{N}" stroke-width="3"/><path d="M24 24l16 12M24 30l16 12M24 36l8 6M30 20l12 9M24 18l0 0" stroke="{C}" stroke-width="3" stroke-linecap="round"/>'+_s("M32 47v9M28 53l4 4 4-4")),
 "boru-onarimi": _w(f'<path d="M14 22h22a8 8 0 0 1 8 8v22" fill="none" stroke="{N}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path d="M14 22h22a8 8 0 0 1 8 8v22" fill="none" stroke="{C}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M26 16l6 12M30 14l-2 16" stroke="{N}" stroke-width="2.6" stroke-linecap="round"/>'),
 "ariza-tespiti": _w(f'<circle cx="28" cy="28" r="12" fill="#fff" stroke="{N}" stroke-width="3.5"/>'+_f("M28 19C28 19 21 27 21 31a7 7 0 0 0 14 0C35 27 28 19 28 19z")+_s("M37 37l13 13")),
 "musluk-vana-tamiri": _w(_s("M18 24h18a8 8 0 0 1 8 8v4")+_s("M18 18v12M12 18h12")+f'<rect x="38" y="36" width="12" height="5" rx="1.5" fill="{N}"/>'+_f("M44 50c0 0-4 5-4 8a4 4 0 0 0 8 0c0-3-4-8-4-8z")),
 "klozet-rezervuar-tamiri": _w(f'<rect x="18" y="12" width="26" height="12" rx="3" fill="none" stroke="{N}" stroke-width="3"/><path d="M18 30h30c0 10-6 16-15 16S18 40 18 30z" fill="none" stroke="{N}" stroke-width="3" stroke-linejoin="round"/><path d="M26 46v7h14v-7" fill="none" stroke="{N}" stroke-width="3" stroke-linejoin="round"/><path d="M22 18h8" stroke="{C}" stroke-width="3" stroke-linecap="round"/>'),
 "pis-su-tesisati": _w(f'<path d="M14 18h22v10h14" fill="none" stroke="{N}" stroke-width="3" stroke-linejoin="round"/><path d="M14 28h14v12h22" fill="none" stroke="{N}" stroke-width="3" stroke-linejoin="round"/><path d="M14 46c4-4 8 4 12 0s8 4 12 0 8 4 12 0" fill="none" stroke="{C}" stroke-width="3" stroke-linecap="round"/>'),
 "banyo-mutfak-tesisati": _w(f'<path d="M14 30h36v6a10 10 0 0 1-10 10H24a10 10 0 0 1-10-10z" fill="none" stroke="{N}" stroke-width="3" stroke-linejoin="round"/><path d="M20 46l-2 6M44 46l2 6M18 30v-8a6 6 0 0 1 12 0" fill="none" stroke="{N}" stroke-width="3" stroke-linecap="round"/>'+_f("M44 16c0 0-3.5 4-3.5 6.5a3.5 3.5 0 0 0 7 0C47.5 20 44 16 44 16z")),
 "tesisat-montaji": _w(f'<path d="M40 14a9 9 0 0 0-10 12L16 40a5 5 0 0 0 7 7l14-14a9 9 0 0 0 12-10l-6 5-6-2-2-6z" fill="{N}"/><circle cx="21" cy="43" r="2" fill="{L}"/>'+_f("M46 44c0 0-3 3.5-3 5.5a3 3 0 0 0 6 0c0-2-3-5.5-3-5.5z")),
 "eski-tesisat-yenileme": _w(f'<path d="M46 26a15 15 0 0 0-26-4M18 38a15 15 0 0 0 26 4" fill="none" stroke="{N}" stroke-width="3.5" stroke-linecap="round"/><path d="M20 14v9h9M44 50v-9h-9" fill="none" stroke="{C}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'),
 "tesisat-bakimi": _w(f'<circle cx="32" cy="32" r="8" fill="none" stroke="{N}" stroke-width="3"/><path d="M32 14v6M32 44v6M14 32h6M44 32h6M19 19l4 4M41 41l4 4M45 19l-4 4M23 41l-4 4" stroke="{C}" stroke-width="4" stroke-linecap="round"/><circle cx="32" cy="32" r="13" fill="none" stroke="{N}" stroke-width="2" stroke-dasharray="3 5"/>'),
}
DEFAULT=_w(_f(DROP))

def icon(slug): return ICONS.get(slug,DEFAULT)

HERO='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 360" role="img" aria-label="Su tesisatı: boru hattı, vana, İngiliz anahtarı ve su damlaları çizimi">
<defs><linearGradient id="p" x1="0" x2="1"><stop offset="0" stop-color="#cfe9ff"/><stop offset="1" stop-color="#8fd0f5"/></linearGradient>
<linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fd0ff"/><stop offset="1" stop-color="#1a7fd0"/></linearGradient></defs>
<circle cx="240" cy="180" r="165" fill="#ffffff" opacity=".07"/><circle cx="240" cy="180" r="120" fill="#ffffff" opacity=".07"/>
<g fill="none" stroke="url(#p)" stroke-width="26" stroke-linecap="round" stroke-linejoin="round">
<path d="M30 110h150a30 30 0 0 1 30 30v70a30 30 0 0 0 30 30h150"/><path d="M210 140V60"/></g>
<g fill="#22b8f0"><rect x="168" y="94" width="30" height="32" rx="6"/><rect x="258" y="200" width="30" height="32" rx="6"/><rect x="198" y="52" width="26" height="22" rx="5"/></g>
<g><rect x="196" y="22" width="30" height="8" rx="4" fill="#e63946"/><rect x="205" y="30" width="12" height="26" fill="#cbd5e1"/></g>
<g transform="translate(330 70) rotate(28)"><path d="M0 0a24 24 0 0 1 34 10l-12 7 2 12-12 5-8-8L-8 52a9 9 0 0 1-14-14l36-34z" fill="#e2e8f0" stroke="#94a3b8" stroke-width="2"/></g>
<g fill="url(#w)"><path d="M70 160c0 0-16 20-16 32a16 16 0 0 0 32 0c0-12-16-32-16-32z"/><path d="M120 240c0 0-11 14-11 22a11 11 0 0 0 22 0c0-8-11-22-11-22z" opacity=".85"/><path d="M400 250c0 0-13 17-13 26a13 13 0 0 0 26 0c0-9-13-26-13-26z"/></g>
<path d="M20 330c30-14 60 14 90 0s60 14 90 0 60 14 90 0 60 14 90 0 60 14 90 0" fill="none" stroke="#5fd0ff" stroke-width="5" stroke-linecap="round" opacity=".7"/>
<path d="M20 346c30-14 60 14 90 0s60 14 90 0 60 14 90 0 60 14 90 0 60 14 90 0" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity=".35"/>
</svg>'''

def write_assets(out):
    import os
    os.makedirs(os.path.join(out,"assets","img"),exist_ok=True)
    open(os.path.join(out,"assets","img","hero-tesisat.svg"),"w",encoding="utf-8").write(HERO)
