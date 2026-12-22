"""Assemble des images en GIF : palette commune (pas de scintillement), trois passages puis arrêt."""
import sys, glob
from PIL import Image
dossier, sortie, durees = sys.argv[1], sys.argv[2], [int(d) for d in sys.argv[3].split(',')]
images = [Image.open(f).convert('RGB') for f in sorted(glob.glob(dossier + '/*.png'))]
fins = [im for im, d in zip(images, durees) if d > 100]
planche = Image.new('RGB', (images[0].width, images[0].height * len(fins)))
for i, im in enumerate(fins): planche.paste(im, (0, i * im.height))
palette = planche.quantize(128)
q = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in images]
q[0].save(sortie, save_all=True, append_images=q[1:], duration=durees, loop=2, optimize=False)
