#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ardent (Arden / Vilis 1011) - plan de ville "style moderne".
Sortie SVG leger (pas de filtres, pas de scripts, pas de polices externes)
directement compatible Owlbear Rodeo.
Lieux = fonctionnaires de Stranded on Arden (Double Adventure 7).
"""
import html

W, H = 1600, 1200
E = []

def add(s):
    E.append(s)

def esc(s):
    return html.escape(str(s), quote=True)

# ---- palette (cartographie plate, fond papier) ----
PAPER   = '#f6f4ec'
GRID    = '#e6e3d6'
INK     = '#2b2f36'
DIM     = '#6f7680'
ROAD_C  = '#c9c5b6'   # casing
ROAD    = '#ffffff'   # chaussée
WATER   = '#cfe0e8'
DIST = {
    'admin':   '#dbe7f4',
    'comite':  '#eae4f4',
    'commerce':'#f7ead8',
    'resid':   '#e9f0e4',
    'consul':  '#f4e7e5',
    'port':    '#dededa',
}
ACC = {
    'admin':   '#3b6ea5',
    'port':    '#455a64',
    'commerce':'#d97b29',
    'taverne': '#8e5aa8',
    'visa':    '#2e8b57',
}

def rect(x, y, w, h, fill, stroke=None, sw=1, rx=0, opacity=None):
    a = f' fill="{fill}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{sw}"'
    if rx:
        a += f' rx="{rx}"'
    if opacity:
        a += f' fill-opacity="{opacity}"'
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{a}/>')

def line(x1, y1, x2, y2, stroke, sw, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

def path(d, fill='none', stroke=None, sw=1):
    a = f' fill="{fill}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"'
    add(f'<path d="{d}"{a}/>')

def text(x, y, s, size=13, anchor='start', fill=INK, weight='normal', style=None, spacing=None):
    a = f' x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"'
    if style:
        a += f' font-style="{style}"'
    if spacing:
        a += f' letter-spacing="{spacing}"'
    add(f'<text{a}>{esc(s)}</text>')

def circle(x, y, r, fill, stroke=None, sw=1):
    a = f' fill="{fill}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{sw}"'
    add(f'<circle cx="{x}" cy="{y}" r="{r}"{a}/>')

def badge(x, y, label, color, r=13):
    circle(x, y, r, color, '#ffffff', 2)
    text(x, y + 4.5, label, 12, 'middle', '#ffffff', 'bold')

# ================= fond =================
rect(0, 0, W, H, PAPER)
for gx in range(0, W + 1, 50):
    line(gx, 0, gx, H, GRID, 1)
for gy in range(0, H + 1, 50):
    line(0, gy, W, gy, GRID, 1)

# ---- baie / océan au sud ----
path(f'M0,1055 C300,1030 520,1075 800,1050 C1080,1025 1350,1065 1600,1040 L1600,1200 L0,1200 Z', fill=WATER)
text(800, 1155, "BAIE D'ARDEN", 15, 'middle', '#7fa3b5', 'bold', spacing=4)

# ================= quartiers =================
def district(x, y, w, h, key, name):
    rect(x, y, w, h, DIST[key], '#b9b5a6', 1.5, rx=14)
    text(x + 16, y + 26, name, 14, 'start', DIM, 'bold', spacing=2)

district(170, 150, 350, 300, 'comite',  'QUARTIER DU COMITÉ ARDEN SOCIETY')
district(560, 150, 480, 300, 'admin',   'QUARTIER ADMINISTRATIF')
district(1080, 150, 360, 300, 'commerce','ZONE COMMERCIALE')
district(170, 500, 1270, 330, 'resid',   'ZONE RÉSIDENTIELLE')
district(560, 500, 480, 330, 'consul',  'QUARTIER CONSULAIRE & SERVICES')
district(1080, 500, 360, 330, 'resid',   '')
district(560, 880, 480, 160, 'port',    'SPATIOPORT ARDEN DOWN (CLASSE C)')

# piste du spatioport
rect(600, 950, 400, 46, '#b9b9b2', None, 0, rx=6)
for x in range(620, 980, 40):
    line(x, 973, x + 18, 973, '#ffffff', 4)
text(800, 1015, 'PISTE 09 / 27', 11, 'middle', DIM, 'bold')

# ================= voirie =================
def road_h(y, x1=100, x2=1500, w=16):
    line(x1, y, x2, y, ROAD_C, w + 8)
    line(x1, y, x2, y, ROAD, w)

def road_v(x, y1=120, y2=1160, w=16):
    line(x, y1, x, y2, ROAD_C, w + 8)
    line(x, y1, x, y2, ROAD, w)

road_h(470)          # boulevard central
road_h(860, x1=170, x2=1440)
road_v(540)
road_v(1060)
road_h(1040, x1=560, x2=1040, w=12)
text(320, 462, 'BOULEVARD IMPÉRIAL', 11, 'start', DIM, 'bold', spacing=2)
text(548, 240, 'AV. DU SPATIOPORT', 10, 'start', DIM, style='italic')

# ================= bâtiments & lieux (fonctionnaires Stranded on Arden) =================
def building(x, y, w, h, name, sub=None):
    rect(x, y, w, h, '#ffffff', '#a9a596', 1.5, rx=4)
    text(x + w / 2, y + h / 2 - (2 if sub else -4), name, 12, 'middle', INK, 'bold')
    if sub:
        text(x + w / 2, y + h / 2 + 13, sub, 10, 'middle', DIM)

# --- Quartier du Comité (A) ---
building(190, 200, 140, 90, 'COMITÉ SOCIÉTY', 'Éducation · Non-résidents')
badge(205, 310, '12', ACC['admin']); badge(245, 310, '19', ACC['admin'])
building(350, 200, 150, 90, 'COMITÉ CENTRAL', 'Arden Society')
badge(365, 310, '31', ACC['admin'])
text(190, 350, 'A1–A2 · créneaux matin/après-midi', 10, 'start', DIM, style='italic')

# --- Quartier administratif (B) ---
building(580, 200, 200, 100, 'ENREGISTREMENT', 'Dép. des vaisseaux')
badge(600, 320, '6', ACC['admin']); badge(636, 320, '13', ACC['admin'])
badge(672, 320, '15', ACC['admin']); badge(708, 320, '16', ACC['admin'])
badge(744, 320, '28', ACC['admin'])
building(800, 200, 220, 100, 'MOUVEMENT SPATIAL', 'HQ + archives')
badge(820, 320, '14', ACC['admin']); badge(856, 320, '20', ACC['admin'])
building(580, 380, 200, 70, 'DOUANES (DÉP.)', None)
badge(600, 465, '17', ACC['admin'])
text(580, 500, 'B1–B3 · le n°16 garde des formulaires de visa vierges dans son coffre', 10, 'start', DIM, style='italic')

# --- Zone commerciale (D) ---
building(1100, 200, 320, 110, 'BUREAUX DES BROKERS', 'marchands')
badge(1140, 330, '23', ACC['commerce']); badge(1190, 330, '25', ACC['commerce'])
badge(1240, 330, '26', ACC['commerce'])
text(1100, 350, 'D1 · pots-de-vin Cr50–200', 10, 'start', DIM, style='italic')

# --- Quartier consulaire & services (E/F/G) ---
building(580, 540, 130, 80, 'IMMIGRATION', None)
badge(600, 640, '21', ACC['admin']); badge(640, 640, '30', ACC['admin'])
building(730, 540, 130, 80, 'PASSEPORTS', None)
badge(750, 640, '29', ACC['visa'])
building(880, 540, 140, 80, 'AVOCAT', 'enregistrement vaisseaux')
badge(900, 640, '22', ACC['admin'])
building(580, 700, 200, 90, 'CONSULAT IMPÉRIAL', 'assistant consul')
badge(610, 810, '32', ACC['admin'])
building(800, 700, 220, 90, 'DÉP. DU COMMERCE', 'délivre le visa de sortie')
badge(830, 810, '33', ACC['visa'])
text(580, 845, '★ n°33 : visa sur simple demande (Cr5) · n°29 : visa contre transport gratuit de formulaires', 10, 'start', ACC['visa'], 'bold')

# --- tavernes (soir) ---
rect(1100, 540, 320, 90, '#f1e9f6', '#c9b6da', 1.5, rx=8)
text(1260, 565, 'TAVERNES & AUBERGES', 12, 'middle', INK, 'bold')
text(1260, 585, 'carousing uniquement le soir (H1)', 10, 'middle', DIM, style='italic')
circle(1140, 610, 13, ACC['taverne'], '#ffffff', 2)
text(1140, 614.5, 'H', 12, 'middle', '#ffffff', 'bold')

# --- Spatioport (I–O) ---
building(580, 880, 130, 0.1, '', None)  # espace réservé (évite chevauchement visuel)
rect(600, 1060, 380, 70, '#ffffff', '#a9a596', 1.5, rx=6)
badge(630, 1095, '0', ACC['port']); badge(672, 1095, '1', ACC['port'])
text(700, 1090, 'BUREAU DU GARDIEN', 11, 'start', INK, 'bold')
text(700, 1106, 'DU PORT (départ)', 11, 'start', INK, 'bold')
badge(810, 1095, '3', ACC['port']); badge(852, 1095, '18', ACC['port'])
text(872, 1090, 'SÉCURITÉ DU PORT', 11, 'start', INK, 'bold')
text(872, 1106, '(enforcer / superviseur)', 10, 'start', DIM)
badge(940, 1095, '27', ACC['port'])
text(960, 1090, 'DÉFENSE PORTUAIRE', 11, 'start', INK, 'bold')
text(960, 1106, '(XO escadre portuaire)', 10, 'start', DIM)
building(1080, 1060, 150, 70, 'BÂT. 134', 'DOUANES')
badge(1100, 1095, '4', ACC['port'])
building(1250, 1060, 170, 70, 'CONTRÔLE SPATIAL', 'local')
badge(1270, 1095, '24', ACC['port'])
text(1290, 1090, 'forge visa (6+)', 9.5, 'start', DIM, style='italic')
badge(1400, 1095, '8', ACC['port'])
text(1420, 1090, 'INSPECTEUR', 11, 'start', INK, 'bold')
text(1420, 1106, 'SÉCURITÉ VAISSEAUX', 10, 'start', DIM)

# ================= légende =================
lx, ly, lw, lh = 40, 40, 300, 240
rect(lx, ly, lw, lh, '#ffffff', '#b9b5a6', 1.5, rx=10)
text(lx + 16, ly + 28, 'LÉGENDE', 13, 'start', INK, 'bold', spacing=2)
items = [
    ('admin',   'Administration / visas'),
    ('port',    'Spatioport & sécurité'),
    ('commerce','Brokers (corruption)'),
    ('taverne', 'Tavernes (soir)'),
    ('visa',    'Délivre un visa de sortie'),
]
for i, (k, label) in enumerate(items):
    yy = ly + 52 + i * 32
    circle(lx + 26, yy - 4, 9, ACC[k], '#ffffff', 1.5)
    text(lx + 44, yy, label, 12, 'start', INK)
text(lx + 16, ly + lh - 14, 'N° = fonctionnaire (Stranded on Arden)', 10, 'start', DIM, style='italic')

# ================= cartouche =================
text(1560, 60, 'ARDENT', 34, 'end', INK, 'bold', spacing=6)
text(1560, 88, 'Capitale d’Arden (Vilis 1011 · C5549CB-8)', 14, 'end', DIM)
text(1560, 110, 'Plan des rencontres — Stranded on Arden · 201-1107', 12, 'end', DIM, style='italic')

# rose des vents
cx, cy = 100, 1120
circle(cx, cy, 22, '#ffffff', '#a9a596', 1.5)
path(f'M{cx},{cy-16} L{cx+6},{cy+8} L{cx},{cy+3} L{cx-6},{cy+8} Z', fill=INK)
text(cx, cy - 28, 'N', 12, 'middle', INK, 'bold')

# échelle : 1 case de grille (50 px) = 250 m
bx, by = 1380, 1150
for i in range(4):
    rect(bx + i * 50, by, 50, 8, INK if i % 2 == 0 else '#ffffff', INK, 1)
text(bx, by - 8, '0', 10, 'start', INK)
text(bx + 200, by - 8, '1 km', 10, 'end', INK)
text(bx + 100, by + 22, '500 m', 9, 'middle', DIM)

# ================= assemblage =================
svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">\n'
    f'<style>text{{font-family:Helvetica,Arial,sans-serif;}}</style>\n'
    + '\n'.join(E) + '\n</svg>\n'
)
out = 'ardent_city_map.svg'
with open(out, 'w', encoding='utf-8') as f:
    f.write(svg)
print(f'{out} : {len(svg)/1024:.1f} Ko, {len(E)} éléments')
