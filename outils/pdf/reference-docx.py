"""Construit reference.docx : les styles Word des documents NormaPrep (utilisés par Pandoc).
Usage : python3 reference-docx.py <reference par défaut de pandoc> reference.docx"""
import sys
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

MARINE, TEXTE, TEAL, DOUX = RGBColor(0x0A,0x0E,0x1A), RGBColor(0x1B,0x23,0x33), RGBColor(0x00,0x7C,0x80), RGBColor(0x5B,0x68,0x80)
doc = Document(sys.argv[1])
def police(style, taille=None, couleur=None, gras=None, italique=None, nom="Calibri"):
    f = style.font; f.name = nom
    rpr = style.element.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
    if rf is None: rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a), nom)
    for a in ('w:asciiTheme','w:hAnsiTheme','w:cstheme','w:eastAsiaTheme'):
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    if taille: f.size = Pt(taille)
    if couleur is not None: f.color.rgb = couleur
    if gras is not None: f.bold = gras
    if italique is not None: f.italic = italique
def fond(style, hexa, bord=None):
    ppr = style.element.get_or_add_pPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),hexa); ppr.append(shd)
    if bord:
        pbdr = OxmlElement('w:pBdr'); g = OxmlElement('w:left')
        for k,v in (('w:val','single'),('w:sz','18'),('w:space','8'),('w:color',bord)): g.set(qn(k),v)
        pbdr.append(g); ppr.append(pbdr)
s_tous = {x.name: x for x in doc.styles}
class _S(dict):
    def __getitem__(self, k): return s_tous[k]
    def __iter__(self): return iter(s_tous.values())
s = _S()
for nom in ('Normal','Body Text','First Paragraph','Compact'):
    if nom in [x.name for x in s]: police(s[nom], 10.5, TEXTE)
police(s['Title'], 26, MARINE, True)
for n, t in (('Heading 1',15),('Heading 2',13),('Heading 3',11.5)):
    police(s[n], t, MARINE, True)
if 'Subtitle' in [x.name for x in s]: police(s['Subtitle'], 11, TEAL, True)
if 'Block Text' in [x.name for x in s]:
    police(s['Block Text'], 9.5, RGBColor(0x23,0x40,0x4A), italique=False); fond(s['Block Text'], 'E8FAFA', '00CFCF')
doc.save(sys.argv[2])
