"""Extrait d'un GIF les images sur lesquelles l'animation s'arrête (la dernière est la vue complète)."""
import sys, os
from PIL import Image
source, dossier = sys.argv[1], sys.argv[2]
im = Image.open(source); fixes = []
for k in range(im.n_frames):
    im.seek(k); image = im.convert('RGB')
    if im.info.get('duration', 0) >= 1000 or k == im.n_frames - 1: fixes.append(image)
for i, f in enumerate(fixes):
    chemin = os.path.join(dossier, f'{os.path.basename(source)}-{i}.png'); f.save(chemin); print(chemin)
