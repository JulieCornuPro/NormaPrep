"""Registres Excel NormaPrep, à la charte (en-têtes marine, niveaux colorés).
Usage : python3 registres.py <dossier de sortie>"""
import sys, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule

SORTIE = sys.argv[1] if len(sys.argv) > 1 else 'sortie'
MARINE, TEAL = '0A0E1A', '00CFCF'
NIVEAUX = {'Élevé': 'FFD6C8', 'Moyen': 'FBEBC2', 'Faible': 'D7F5E3'}
fin = Side(style='thin', color='D9DEE7'); BORD = Border(left=fin, right=fin, top=fin, bottom=fin)

def bandeau(ws, titre, ref, largeur):
    ws['A1'] = 'norma//prep'; ws['A1'].font = Font(bold=True, size=14, color=MARINE)
    ws['A2'] = f'{ref} · {titre}'; ws['A2'].font = Font(bold=True, size=11, color='007C80')
    ws['A3'] = 'Modèle réservé aux abonnés NormaPrep, adaptable pour un usage interne'
    ws['A3'].font = Font(italic=True, size=9, color='5B6880')

def entetes(ws, ligne, colonnes):
    for i, (nom, larg) in enumerate(colonnes, start=1):
        c = ws.cell(ligne, i, nom)
        c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor=MARINE)
        c.alignment = Alignment(wrap_text=True, vertical='center'); c.border = BORD
        ws.column_dimensions[c.column_letter].width = larg
    ws.row_dimensions[ligne].height = 36
    ws.freeze_panes = ws.cell(ligne + 1, 3)

def couleurs_niveaux(ws, plage):
    for niv, coul in NIVEAUX.items():
        ws.conditional_formatting.add(plage, CellIsRule(operator='equal', formula=[f'"{niv}"'], fill=PatternFill('solid', fgColor=coul)))

def registre_des_risques():
    wb = Workbook()
    # --- Critères (grille de niveau) ---
    cr = wb.active; cr.title = 'Critères'
    bandeau(cr, 'Grille de niveau de risque', 'NP-REG-01', 0)
    cr['A5'] = 'Gravité \\ Vraisemblance'; cr['A5'].font = Font(bold=True)
    for j, v in enumerate(['V1', 'V2', 'V3', 'V4'], start=2):
        cr.cell(5, j, v).font = Font(bold=True)
    grille = [('G4', ['Élevé', 'Élevé', 'Élevé', 'Élevé']), ('G3', ['Moyen', 'Moyen', 'Élevé', 'Élevé']),
              ('G2', ['Faible', 'Moyen', 'Moyen', 'Élevé']), ('G1', ['Faible', 'Faible', 'Faible', 'Moyen'])]
    for i, (g, ligne) in enumerate(grille, start=6):
        cr.cell(i, 1, g).font = Font(bold=True)
        for j, val in enumerate(ligne, start=2):
            c = cr.cell(i, j, val); c.border = BORD; c.alignment = Alignment(horizontal='center')
    couleurs_niveaux(cr, 'B6:E9')
    cr['A11'] = 'Adaptez cette grille à vos critères approuvés (modèle NP-POL-02). Les niveaux du registre se recalculent.'
    cr['A11'].font = Font(italic=True, color='5B6880')
    cr.column_dimensions['A'].width = 24
    for col in 'BCDE': cr.column_dimensions[col].width = 12

    # --- Registre ---
    ws = wb.create_sheet('Registre', 0)
    bandeau(ws, 'Registre des risques', 'NP-REG-01', 0)
    cols = [('N°', 7), ('Risque (scénario)', 38), ('Activité ou valeur métier', 22), ('Bien support', 18),
            ('Propriétaire du risque', 18), ('Gravité', 9), ('Vraisemblance', 12), ('Niveau initial', 11),
            ('Mesures existantes', 30), ('Traitement', 14), ('Mesures prévues', 30), ('Responsable des mesures', 18),
            ('Échéance', 11), ('Avancement', 13), ('Gravité résiduelle', 10), ('Vraisemblance résiduelle', 12),
            ('Niveau résiduel', 11), ('Acceptation (réf. formulaire, décideur)', 24), ('Dernière revue', 11),
            ('Prochaine revue', 11), ('Indicateur de risque (KRI)', 24), ('Commentaires', 26)]
    L = 5; entetes(ws, L, cols)
    exemple = ['R-001', "Un rançongiciel chiffre les serveurs de production après l'intrusion par un accès distant de prestataire",
               'Production et expédition des commandes', 'Serveurs de production', 'Directeur industriel', 'G4', 'V3', None,
               'Sauvegardes quotidiennes ; antivirus', 'Réduire', "MFA sur les accès distants ; sauvegardes isolées et testées chaque mois",
               'Responsable informatique', '2027-03-31', 'En cours', 'G4', 'V1', None, '', '2026-12-01', '2027-06-01',
               'Comptes distants sans MFA (seuil : 0)', "Ligne d'exemple, à supprimer"]
    for j, v in enumerate(exemple, start=1):
        c = ws.cell(L + 1, j, v); c.font = Font(italic=True, color='5B6880')
    derniere = L + 300
    for r in range(L + 1, derniere + 1):
        for col, (g, v) in (('H', ('F', 'G')), ('Q', ('O', 'P'))):
            ws[f'{col}{r}'] = (f'=IF(OR({g}{r}="",{v}{r}=""),"",INDEX(Critères!$B$6:$E$9,'
                               f'MATCH({g}{r},Critères!$A$6:$A$9,0),MATCH({v}{r},Critères!$B$5:$E$5,0)))')
        for c in ws[r]: c.alignment = Alignment(wrap_text=True, vertical='top'); c.border = BORD
    def liste(valeurs, *plages):
        dv = DataValidation(type='list', formula1='"' + ','.join(valeurs) + '"', allow_blank=True)
        ws.add_data_validation(dv)
        for p in plages: dv.add(p)
    liste(['G1', 'G2', 'G3', 'G4'], f'F{L+1}:F{derniere}', f'O{L+1}:O{derniere}')
    liste(['V1', 'V2', 'V3', 'V4'], f'G{L+1}:G{derniere}', f'P{L+1}:P{derniere}')
    liste(['Réduire', 'Éviter', 'Transférer ou partager', 'Accepter'], f'J{L+1}:J{derniere}')
    liste(['À lancer', 'En cours', 'Terminé', 'En retard'], f'N{L+1}:N{derniere}')
    couleurs_niveaux(ws, f'H{L+1}:H{derniere}'); couleurs_niveaux(ws, f'Q{L+1}:Q{derniere}')
    ws.auto_filter.ref = f'A{L}:V{derniere}'

    # --- Cartographie ---
    ca = wb.create_sheet('Cartographie', 1)
    bandeau(ca, 'Cartographie des risques', 'NP-REG-01', 0)
    for bloc, (titre, cg, cv) in enumerate((('Risque initial', 'F', 'G'), ('Risque résiduel', 'O', 'P'))):
        x = 1 + bloc * 7
        t = ca.cell(5, x, titre); t.font = Font(bold=True, size=12, color=MARINE)
        for j, v in enumerate(['V1', 'V2', 'V3', 'V4']):
            ca.cell(6, x + 1 + j, v).font = Font(bold=True)
        for i, (g, ligne) in enumerate(grille):
            ca.cell(7 + i, x, g).font = Font(bold=True)
            for j, v in enumerate(['V1', 'V2', 'V3', 'V4']):
                c = ca.cell(7 + i, x + 1 + j, f'=COUNTIFS(Registre!${cg}${L+1}:${cg}${derniere},"{g}",Registre!${cv}${L+1}:${cv}${derniere},"{v}")')
                c.alignment = Alignment(horizontal='center', vertical='center'); c.border = BORD
                c.fill = PatternFill('solid', fgColor=NIVEAUX[ligne[j]]); c.font = Font(bold=True, size=12)
                ca.column_dimensions[c.column_letter].width = 9
            ca.row_dimensions[7 + i].height = 30
    ca['A13'] = "Chaque case compte les risques du registre (ligne d'exemple comprise tant qu'elle n'est pas supprimée)."
    ca['A13'].font = Font(italic=True, color='5B6880')

    # --- Mode d'emploi ---
    me = wb.create_sheet("Mode d'emploi")
    bandeau(me, "Mode d'emploi", 'NP-REG-01', 0)
    for i, l in enumerate([
        "Une ligne par risque, avec un propriétaire métier nommé (une fonction, pas une personne).",
        "Gravité et vraisemblance se choisissent dans les listes ; les niveaux se calculent avec la grille de l'onglet Critères.",
        "Tout risque accepté renvoie à un formulaire d'acceptation signé au niveau prévu (modèle NP-COM-01).",
        "Chaque propriétaire revoit ses risques à la date de prochaine revue, et après tout changement important ou incident.",
        "L'onglet Cartographie se met à jour seul et peut être présenté tel quel en comité.",
    ], start=5):
        me.cell(i, 1, '• ' + l)
    me.column_dimensions['A'].width = 120
    os.makedirs(SORTIE, exist_ok=True)
    wb.save(os.path.join(SORTIE, 'NP-REG-01_registre-des-risques.xlsx'))
    print('Excel : NP-REG-01_registre-des-risques.xlsx')

registre_des_risques()
