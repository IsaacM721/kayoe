#!/usr/bin/env python3
"""Copias WebP de 640 px de las fotos de public/images/ para las tarjetas.

src/data/images.ts las usa cuando una tarjeta pide 640 px o menos.
Uso: python3 scripts/make-small-images.py  (necesita Pillow). Corre de nuevo al añadir fotos.
"""
from pathlib import Path
from PIL import Image

src = Path(__file__).resolve().parent.parent / 'public' / 'images'
out = src / 'sm'
out.mkdir(exist_ok=True)
n = 0
for f in sorted(src.iterdir()):
    if f.suffix.lower() not in ('.jpg', '.jpeg', '.png', '.webp') or f.stem == 'logo':
        continue
    dest = out / f'{f.stem}.webp'
    if dest.exists() and dest.stat().st_mtime >= f.stat().st_mtime:
        continue
    im = Image.open(f)
    im = im.convert('RGB')
    im.thumbnail((640, 640), Image.LANCZOS)
    im.save(dest, 'WEBP', quality=72, method=6)
    n += 1
print(f'{n} copias nuevas en {out}')
