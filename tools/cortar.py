"""Recorta una lámina de stickers en celdas, quita el fondo blanco y guarda webp.
Uso: python3 tools/cortar.py lamina.png carpeta_salida nombre1,nombre2,... [filas] [cols]
"""
import sys, numpy as np, cv2
from PIL import Image
src, out, nombres = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
F = int(sys.argv[4]) if len(sys.argv) > 4 else 3
C = int(sys.argv[5]) if len(sys.argv) > 5 else 3
_o = Image.open(src).convert('RGBA'); _b = Image.new('RGBA', _o.size, (255, 255, 255, 255)); _b.alpha_composite(_o)
im = np.array(_b.convert('RGB'))  # transparencia -> blanco
H, W = im.shape[:2]
no_blanco = (im.min(axis=2) < 235).astype(np.uint8)
# componentes conectados (dilatados un poco para unir trazos finos)
dil = cv2.dilate(no_blanco, np.ones((5, 5), np.uint8))
n, lab, stats, cent = cv2.connectedComponentsWithStats(dil, 8)
import os; os.makedirs(out, exist_ok=True)
for idx, nombre in enumerate(nombres):
    f, c = divmod(idx, C)
    sel = [i for i in range(1, n) if stats[i, 4] > 150 and int(cent[i][0] * C / W) == c and int(cent[i][1] * F / H) == f]
    if not sel: print('vacío', nombre); continue
    x0 = min(stats[i, 0] for i in sel); y0 = min(stats[i, 1] for i in sel)
    x1 = max(stats[i, 0] + stats[i, 2] for i in sel); y1 = max(stats[i, 1] + stats[i, 3] for i in sel)
    m = 6; x0, y0, x1, y1 = max(0, x0 - m), max(0, y0 - m), min(W, x1 + m), min(H, y1 + m)
    crop = im[y0:y1, x0:x1].copy()
    labc = lab[y0:y1, x0:x1]; keep = np.isin(labc, sel); ajeno = (labc > 0) & ~keep  # restos de celdas vecinas
    # fondo = blanco conectado al borde (relleno desde el borde)
    blanco = (crop.min(axis=2) >= 232).astype(np.uint8)
    h, w = blanco.shape
    ff = np.zeros((h + 2, w + 2), np.uint8); fondo = blanco.copy()
    for (yy, xx) in [(0, 0), (0, w - 1), (h - 1, 0), (h - 1, w - 1)] + [(0, x) for x in range(0, w, 7)] + [(h - 1, x) for x in range(0, w, 7)] + [(y, 0) for y in range(0, h, 7)] + [(y, w - 1) for y in range(0, h, 7)]:
        if fondo[yy, xx] == 1: cv2.floodFill(fondo, ff, (xx, yy), 2)
    alpha = np.where((fondo == 2) | ajeno, 0, 255).astype(np.uint8)
    alpha = cv2.GaussianBlur(alpha, (3, 3), 0)
    rgba = np.dstack([crop, alpha])
    img = Image.fromarray(rgba, 'RGBA')
    img.thumbnail((512, 512), Image.LANCZOS)
    img.save(f'{out}/{nombre}.webp', 'WEBP', quality=88)
    print(nombre, img.size)
