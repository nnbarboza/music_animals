"""Quita fondo blanco y sombra suave de una figura 3D suelta.
Uso: python3 tools/cortar3d.py entrada.png salida.webp [estricto]
  estricto: para personajes casi blancos (Miranda): solo quita blanco puro y no busca huecos."""
import sys, numpy as np, cv2
from PIL import Image
o = Image.open(sys.argv[1]).convert('RGBA'); b = Image.new('RGBA', o.size, (255, 255, 255, 255)); b.alpha_composite(o)
im = np.array(b.convert('RGB')); H, W = im.shape[:2]
hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV)
# fondo/sombra: claro y poco saturado, conectado al borde
EST = len(sys.argv) > 3
claro = (((hsv[..., 2] > 248) & (hsv[..., 1] < 5)) if EST else ((hsv[..., 2] > 150) & (hsv[..., 1] < 22))).astype(np.uint8)
ff = np.zeros((H + 2, W + 2), np.uint8); f = claro.copy()
for x in range(0, W, 5):
    for y in (0, H - 1):
        if f[y, x] == 1: cv2.floodFill(f, ff, (x, y), 2)
for y in range(0, H, 5):
    for x in (0, W - 1):
        if f[y, x] == 1: cv2.floodFill(f, ff, (x, y), 2)
# huecos cerrados de fondo (entre cola y pierna, entre pies): blanco puro y grande
hueco = ((hsv[..., 2] > 238) & (hsv[..., 1] < 12) & (f != 2)).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(hueco, 8)
for i in range(1, n):
    if st[i, 4] > 800 and not EST: f[lab == i] = 2
if EST:
    # huecos de blanco puro y sombra gris neutra en la franja de abajo
    puro = ((hsv[..., 2] > 248) & (hsv[..., 1] < 5) & (f != 2)).astype(np.uint8)
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(puro, 8)
    ys = np.where((f != 2).any(axis=1))[0]; y_lo = int(ys.max() - (ys.max() - ys.min()) * 0.10)
    y_mid = int(ys.min() + (ys.max() - ys.min()) * 0.5)  # solo huecos en la mitad de abajo (tentáculos)
    for i in range(1, n2):
        if st2[i, 4] > 300 and st2[i, 1] > y_mid: f[lab2 == i] = 2
    sombra = (hsv[..., 1] < 7) & (hsv[..., 2] > 190)
    sombra[:y_lo] = False
    f[sombra] = 2
alpha = np.where(f == 2, 0, 255).astype(np.uint8)
alpha = cv2.morphologyEx(alpha, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
alpha = cv2.GaussianBlur(alpha, (3, 3), 0)
ys, xs = np.where(alpha > 10); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
img = Image.fromarray(np.dstack([im, alpha])[y0:y1, x0:x1], 'RGBA'); img.thumbnail((700, 700), Image.LANCZOS)
import os; os.makedirs(os.path.dirname(sys.argv[2]) or ".", exist_ok=True); img.save(sys.argv[2], 'WEBP', quality=90); print(img.size)
