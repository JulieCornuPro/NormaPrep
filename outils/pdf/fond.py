"""Pose un fond uni sous toutes les pages d'un PDF, marges comprises (le navigateur les laisse blanches)."""
import sys, logging
logging.disable(logging.WARNING)
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject, NameObject, ArrayObject
fichier, couleur = sys.argv[1], sys.argv[2]
r, v, b = (int(couleur[i:i+2], 16) / 255 for i in (0, 2, 4))
w = PdfWriter(clone_from=PdfReader(fichier))
for page in w.pages:
    l, h = float(page.mediabox.width), float(page.mediabox.height)
    flux = DecodedStreamObject(); flux.set_data(f'q {r:.4f} {v:.4f} {b:.4f} rg -5 -5 {l + 10:.2f} {h + 10:.2f} re f Q\n'.encode())
    c = page.raw_get(NameObject('/Contents')); avant = list(c.get_object()) if isinstance(c.get_object(), ArrayObject) else [c]
    page[NameObject('/Contents')] = ArrayObject([w._add_object(flux), *avant])
w.write(fichier)
