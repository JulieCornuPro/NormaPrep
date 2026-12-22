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


def cadre(ws, debut, fin):
    """Retour à la ligne et bordures sur les lignes de saisie."""
    for r in ws.iter_rows(min_row=debut, max_row=fin):
        for c in r:
            c.alignment = Alignment(wrap_text=True, vertical='top'); c.border = BORD

def liste(ws, valeurs, plage):
    dv = DataValidation(type='list', formula1='"' + ','.join(valeurs) + '"', allow_blank=True)
    ws.add_data_validation(dv); dv.add(plage)

def exemple(ws, ligne, valeurs):
    for j, v in enumerate(valeurs, start=1):
        ws.cell(ligne, j, v).font = Font(italic=True, color='5B6880')

def mode_emploi(wb, ref, lignes):
    me = wb.create_sheet("Mode d'emploi"); bandeau(me, "Mode d'emploi", ref, 0)
    for i, l in enumerate(lignes, start=5): me.cell(i, 1, '• ' + l).alignment = Alignment(wrap_text=True)
    me.column_dimensions['A'].width = 120

def enregistrer(wb, nom):
    os.makedirs(SORTIE, exist_ok=True); wb.save(os.path.join(SORTIE, nom)); print('Excel : ' + nom)

def registre_des_derogations():
    ref = 'NP-REG-02'; wb = Workbook(); ws = wb.active; ws.title = 'Dérogations'; L, F = 5, 205
    bandeau(ws, 'Registre des dérogations', ref, 0)
    entetes(ws, L, [('N°', 8), ('Exigence concernée (politique, standard)', 30), ('Demandeur (fonction)', 20), ('Date de la demande', 12),
        ('Périmètre (système, personnes)', 26), ('Motif', 30), ('Risque évalué', 12), ('Mesures compensatoires', 32), ('Décision', 13),
        ('Décideur (fonction, différent du demandeur)', 22), ('Date de la décision', 12), ("Date d'expiration", 12), ('État', 16), ('Suite donnée', 18), ('Commentaires', 28)])
    exemple(ws, L + 1, ['D-001', "Standard d'authentification : MFA pour tout accès distant", "Responsable de l'atelier", '2026-11-02',
        'Poste de supervision de la ligne 3', 'Logiciel du fabricant incompatible avec la MFA', 'Moyen',
        "Poste isolé sur un segment réseau dédié ; accès distant ouvert à la demande et journalisé", 'Accordée', 'Directeur industriel',
        '2026-11-09', '2027-05-09', None, '', "Ligne d'exemple, à supprimer"])
    from datetime import date
    for col in 'DKL':
        c = ws[f'{col}{L+1}']; c.value = date.fromisoformat(c.value)
        for r in range(L + 1, F + 1): ws[f'{col}{r}'].number_format = 'dd/mm/yyyy'
    for r in range(L + 1, F + 1):
        ws[f'M{r}'] = (f'=IF(L{r}="","",IF(I{r}<>"Accordée","",IF(N{r}="Levée","Levée",IF(L{r}<TODAY(),"Expirée",'
                       f'IF(L{r}-TODAY()<=30,"Expire sous 30 j","Active")))))')
    cadre(ws, L + 1, F)
    liste(ws, ['Faible', 'Moyen', 'Élevé'], f'G{L+1}:G{F}'); liste(ws, ['En analyse', 'Accordée', 'Refusée'], f'I{L+1}:I{F}')
    liste(ws, ['Renouvelée', 'Mise en conformité', 'Activité restreinte', 'Activité arrêtée', 'Levée'], f'N{L+1}:N{F}')
    couleurs_niveaux(ws, f'G{L+1}:G{F}')
    for etat, coul in (('Expirée', 'FFD6C8'), ('Expire sous 30 j', 'FBEBC2'), ('Active', 'D7F5E3')):
        ws.conditional_formatting.add(f'M{L+1}:M{F}', CellIsRule(operator='equal', formula=[f'"{etat}"'], fill=PatternFill('solid', fgColor=coul)))
    ws.auto_filter.ref = f'A{L}:O{F}'

    tr = wb.create_sheet('Traçabilité'); bandeau(tr, 'Traçabilité des exigences', ref, 0)
    entetes(tr, L, [('N°', 8), ('Exigence', 42), ('Source (loi, norme, contrat)', 30), ('Responsable (fonction)', 24), ('Preuve attendue', 36), ('Contrôle', 36), ('Dernier contrôle', 13), ('Résultat', 14)])
    exemple(tr, L + 1, ['E-001', "Les droits d'accès sont revus au moins une fois par an", "ISO 27001 A.5.18 ; contrat d'un client", 'Responsable de chaque application',
        'Compte rendu de revue daté, liste des droits retirés', "Vérification sur un échantillon d'applications", '', ''])
    cadre(tr, L + 1, 105); liste(tr, ['Conforme', 'Partiel', 'Non conforme'], f'H{L+1}:H105')
    mode_emploi(wb, ref, ["Une dérogation est une acceptation de risque : chaque ligne a un décideur au bon niveau et une date d'expiration.",
        "Le demandeur n'approuve jamais sa propre dérogation.",
        "La colonne État se calcule seule à partir de la décision et de la date d'expiration.",
        "Une dérogation expirée et non renouvelée ne vaut plus : mise en conformité, restriction ou arrêt de l'activité.",
        "De nombreuses dérogations sur la même exigence signalent souvent une règle à revoir.",
        "L'onglet Traçabilité relie chaque exigence de la politique à sa source, à son responsable et à sa preuve."])
    enregistrer(wb, 'NP-REG-02_registre-des-derogations.xlsx')

def grille(ref, nom, onglet, titre, champs, questions, emploi, reponses=('Oui', 'Partiel', 'Non')):
    """Grille de questions groupées par thème, avec un bilan calculé."""
    wb = Workbook(); ws = wb.active; ws.title = onglet; bandeau(ws, titre, ref, 0)
    for i, c in enumerate(champs, start=5): ws.cell(i, 1, c).font = Font(bold=True)
    L = 5 + len(champs) + 1; F = L + len(questions)
    entetes(ws, L, [('Thème', 24), ('Question', 62), ('Réponse', 12), ('Constat, preuve', 38), ('Action proposée', 36), ('Responsable', 20), ('Échéance', 13)])
    for i, (th, q) in enumerate(questions, start=L + 1):
        ws.cell(i, 1, th); ws.cell(i, 2, q)
    cadre(ws, L + 1, F); liste(ws, list(reponses), f'C{L+1}:C{F}')
    for rep, coul in zip(reponses, ('D7F5E3', 'FBEBC2', 'FFD6C8')):
        ws.conditional_formatting.add(f'C{L+1}:C{F}', CellIsRule(operator='equal', formula=[f'"{rep}"'], fill=PatternFill('solid', fgColor=coul)))
    ws.cell(F + 2, 1, 'Bilan').font = Font(bold=True, size=12)
    for k, rep in enumerate(reponses): ws.cell(F + 3 + k, 1, rep); ws.cell(F + 3 + k, 2, f'=COUNTIF(C{L+1}:C{F},"{rep}")').alignment = Alignment(horizontal='left')
    ws.cell(F + 6, 1, 'Sans réponse'); ws.cell(F + 6, 2, f'=COUNTBLANK(C{L+1}:C{F})').alignment = Alignment(horizontal='left')
    ws.cell(F + 7, 1, 'Conclusion').font = Font(bold=True)
    mode_emploi(wb, ref, emploi); enregistrer(wb, nom)

def grille_de_revue():
    grille('NP-CHK-01', 'NP-CHK-01_revue-de-politique.xlsx', 'Revue', "Grille de revue d'une politique",
        ['Politique revue', 'Version', 'Date de la revue', 'Participants (fonctions)', 'Approuvée par'], [
        ('Pertinence', "Le texte traite-t-il des risques actuels de l'organisation ?"),
        ('Pertinence', 'Couvre-t-il les obligations en vigueur (NIS2, contrats, autres réglementations) ?'),
        ('Pertinence', "Reflète-t-il l'organisation actuelle (entités, métiers, télétravail, cloud) ?"),
        ('Exactitude', 'Les références (lois, normes, documents internes) sont-elles à jour ?'),
        ('Exactitude', 'Les fonctions citées existent-elles encore ?'),
        ('Exactitude', 'Les principes sont-ils réellement appliqués ?'),
        ('Exhaustivité', 'Tous les sujets, périmètres et catégories de personnes nécessaires sont-ils couverts ?'),
        ('Exhaustivité', 'Les dérogations récurrentes ont-elles été examinées pour savoir si une règle est à revoir ?'),
        ('Exhaustivité', 'Les deux engagements de la direction (exigences applicables, amélioration continue) figurent-ils ?'),
        ('Exhaustivité', 'Chaque exigence est-elle reliée à une source, un responsable et une preuve ?'),
        ('Clarté', "Un non-spécialiste comprend-il ce qu'on attend de lui ?"),
        ('Clarté', 'Les sigles et termes techniques sont-ils définis ?'),
        ], ["Remplissez la grille avec les métiers, l'informatique, le juridique et les ressources humaines.",
            "Une réponse « Partiel » ou « Non » appelle une action, un responsable et une échéance.",
            "Gardez la grille même si la revue conclut qu'aucun changement n'est nécessaire : elle sert de preuve."])

def autodiagnostic():
    grille('NP-CHK-02', 'NP-CHK-02_autodiagnostic-gouvernance.xlsx', 'Autodiagnostic', 'Autodiagnostic de la gouvernance de la sécurité',
        ['Organisation', 'Date', 'Répondants (fonctions)'], [
        ('Évaluer', "La direction a-t-elle examiné la situation de la sécurité au cours des douze derniers mois ?"),
        ('Évaluer', "Les projets importants font-ils l'objet d'une analyse des risques avant la décision de les lancer ?"),
        ('Évaluer', 'La direction sait-elle quelles activités doivent absolument continuer en cas de cyberattaque ?'),
        ('Orienter', 'La politique de sécurité est-elle approuvée par la direction, et datée ?'),
        ('Orienter', "L'appétit pour le risque est-il écrit, même en quelques phrases ?"),
        ('Orienter', 'Un budget de sécurité est-il décidé en fonction des priorités fixées ?'),
        ('Surveiller', 'La direction reçoit-elle des indicateurs de sécurité à un rythme régulier ?'),
        ('Surveiller', 'Les retards sur les actions décidées remontent-ils jusqu\'à la direction ?'),
        ('Surveiller', "Un regard indépendant (audit interne ou externe) porte-t-il sur la sécurité ?"),
        ('Communiquer', 'Le responsable de la sécurité a-t-il un accès direct à la direction ?'),
        ('Communiquer', 'Les décisions de la direction sur la sécurité sont-elles consignées par écrit ?'),
        ('Communiquer', "Les dirigeants ont-ils suivi une formation à la sécurité, comme le demande NIS2 aux entités concernées ?"),
        ], ["Faites répondre séparément un membre de la direction et le responsable de la sécurité, puis comparez : les écarts sont souvent plus instructifs que les réponses.",
            "Répondez « Oui » seulement si vous pouvez montrer une preuve (compte rendu, document daté, indicateur).",
            "Choisissez deux ou trois actions prioritaires plutôt que de traiter tous les « Non » à la fois."])

def matrice_raci():
    ref = 'NP-REG-03'; wb = Workbook(); ws = wb.active; ws.title = 'Matrice'; L, F, N = 5, 65, 10
    from openpyxl.utils import get_column_letter as col
    d, f = col(3), col(2 + N); ct = 3 + N; plage = f'{d}{L+1}:{f}{F}'
    bandeau(ws, 'Matrice RACI de la sécurité', ref, 0)
    roles = ['Direction générale', 'RSSI', 'DSI', 'Directeur des opérations', 'Ressources humaines', 'Juridique', 'Prestataire'] + ['[Fonction]'] * (N - 7)
    entetes(ws, L, [('N°', 6), ('Activité', 46)] + [(r, 15) for r in roles] + [('Contrôle', 16), ('Preuve attendue, commentaires', 40)])
    lignes = [('Approuver la politique de sécurité', 'A R C C C C I', 'Compte rendu daté'),
        ("Accepter un risque sur l'activité d'expédition", 'I C C A/R . . .', "Formulaire d'acceptation"),
        ('Tester la restauration des sauvegardes', 'I C R A . . R', 'Rapport de test mensuel'),
        ('Corriger les failles critiques', 'I C A/R I . . R', 'Indicateur de délai'),
        ("Revoir les accès au système d'expédition", '. C R A . . .', 'Liste des accès validée'),
        ("Retirer les accès au départ d'un salarié", '. C R I A . .', 'Comparaison des départs et des comptes'),
        ("Analyser les risques d'un nouveau fournisseur", 'I R C A . C .', 'Fiche fournisseur'),
        ('Sensibiliser les salariés', 'I A/R I R R . .', 'Liste des participants'),
        ('Notifier un incident aux autorités', 'A R C C . C C', 'Accusé de réception'),
        ("Auditer le dispositif de sécurité", 'A C C C . . .', "Rapport d'audit indépendant (à attribuer : qui réalise ?)")]
    for i, (a, r, p) in enumerate(lignes, start=L + 1):
        exemple(ws, i, [i - L, a] + [('' if x == '.' else x) for x in r.split()] + [''] * (N - 7) + [None, p])
    for r in range(L + 1, F + 1):
        z = f'{d}{r}:{f}{r}'
        ws.cell(r, ct, f'=IF(B{r}="","",IF(COUNTIF({z},"A*")=0,"Aucun A",IF(COUNTIF({z},"A*")>1,"Plusieurs A",IF(COUNTIF({z},"*R")=0,"Aucun R","Complet"))))')
    cadre(ws, L + 1, F); liste(ws, ['R', 'A', 'A/R', 'C', 'I'], plage)
    for row in ws[plage]:
        for c in row: c.alignment = Alignment(horizontal='center', vertical='top')
    for v, coul in (('A', 'FFD6C8'), ('A/R', 'FFD6C8'), ('R', 'CFF3F3'), ('C', 'FBEBC2'), ('I', 'E7EAF0')):
        ws.conditional_formatting.add(plage, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=coul)))
    zc = f'{col(ct)}{L+1}:{col(ct)}{F}'
    for v, coul in (('Aucun A', 'FFD6C8'), ('Plusieurs A', 'FFD6C8'), ('Aucun R', 'FBEBC2'), ('Complet', 'D7F5E3')):
        ws.conditional_formatting.add(zc, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=coul)))
    ws.auto_filter.ref = f'A{L}:{col(ct+1)}{F}'
    ch = wb.create_sheet('Charge par rôle'); bandeau(ch, 'Charge par rôle', ref, 0)
    entetes(ch, 5, [('Rôle', 30), ('Rend des comptes (A)', 16), ('Réalise (R)', 14), ('Consulté (C)', 14), ('Informé (I)', 14), ('Part des A', 12)])
    for k in range(N):
        r, c = 6 + k, col(3 + k); z = f'Matrice!${c}${L+1}:${c}${F}'
        for j, form in enumerate([f'=Matrice!{c}{L}', f'=COUNTIF({z},"A*")', f'=COUNTIF({z},"*R")', f'=COUNTIF({z},"C")', f'=COUNTIF({z},"I")',
                                  f'=IF(SUM($B$6:$B${5+N})=0,"",B{r}/SUM($B$6:$B${5+N}))'], start=1):
            x = ch.cell(r, j, form); x.border = BORD
        ch.cell(r, 6).number_format = '0%'
    mode_emploi(wb, ref, ["Les lignes en italique sont des exemples, à modifier ou à supprimer. Remplacez les colonnes par vos propres fonctions, sans noms de personnes.",
        "R : réalise le travail. A : rend des comptes sur le résultat, une seule fonction par ligne. A/R : la même fonction fait les deux. C : consulté avant ou pendant. I : informé du résultat.",
        "La colonne Contrôle signale les lignes sans A, avec plusieurs A, ou sans R. La dernière ligne d'exemple est volontairement incomplète.",
        "L'onglet Charge par rôle montre qui rend des comptes sur trop d'activités à la fois.",
        "Remplissez la matrice en réunion, en commençant par une dizaine d'activités partagées entre plusieurs services.",
        "Relisez-la chaque année, et à chaque départ, réorganisation ou incident."])
    enregistrer(wb, 'NP-REG-03_matrice-raci.xlsx')

def besoins_de_securite():
    ref = 'NP-REG-04'; wb = Workbook(); ws = wb.active; ws.title = 'Besoins'; L, F = 5, 105
    bandeau(ws, 'Besoins de sécurité des informations', ref, 0)
    entetes(ws, L, [('N°', 7), ('Activité ou information', 34), ('Répondant métier (fonction)', 24), ('Confidentialité', 15), ('Raison', 34),
        ('Intégrité', 11), ('Raison', 34), ('Disponibilité', 14), ('Raison', 34), ('Besoin le plus fort', 12), ('Critère(s) concerné(s)', 24), ('Date', 12)])
    from datetime import date
    for i, v in enumerate([
        ['B-001', 'Planning des expéditions', 'Directeur des opérations', 2, 'Gêne interne si un tiers le lit', 3, 'Un planning faux envoie des camions au mauvais endroit', 3, 'Sans planning les camions restent à quai ; limite fixée à une journée'],
        ['B-002', 'Grille tarifaire des clients', 'Directeur commercial', 3, "Un client serait lésé si un concurrent la lisait", 3, 'Une erreur de prix entraîne une perte', 2, 'Les tarifs en cours sont connus des commerciaux'],
    ], start=L + 1): exemple(ws, i, v + [None, None, date(2026, 12, 1)])
    for r in range(L + 1, F + 1):
        ws[f'J{r}'] = f'=IF(COUNT(D{r},F{r},H{r})<3,"",MAX(D{r},F{r},H{r}))'
        ws[f'K{r}'] = f'=IF(J{r}="","",TRIM(IF(D{r}=J{r},"C ","")&IF(F{r}=J{r},"I ","")&IF(H{r}=J{r},"D","")))'
        ws[f'L{r}'].number_format = 'dd/mm/yyyy'
    cadre(ws, L + 1, F)
    dv = DataValidation(type='list', formula1='"1,2,3,4"', allow_blank=True); ws.add_data_validation(dv)
    for c in 'DFH': dv.add(f'{c}{L+1}:{c}{F}')
    for c in 'DFHJ':
        for n, coul in ((4, 'FFD6C8'), (3, 'FBEBC2'), (2, 'D7F5E3')):
            ws.conditional_formatting.add(f'{c}{L+1}:{c}{F}', CellIsRule(operator='equal', formula=[str(n)], fill=PatternFill('solid', fgColor=coul)))
        for r in range(L + 1, F + 1): ws[f'{c}{r}'].alignment = Alignment(horizontal='center', vertical='top')
    ws.auto_filter.ref = f'A{L}:L{F}'
    ec = wb.create_sheet('Échelle'); bandeau(ec, 'Échelle des besoins', ref, 0)
    entetes(ec, L, [('Niveau', 14), ("Confidentialité : si l'information fuite…", 40), ('Intégrité : si elle est fausse…', 40), ("Disponibilité : l'activité peut s'en passer…", 40)])
    for i, v in enumerate([['1. Faible', 'Aucune gêne, elle est publique', "L'erreur se corrige sans conséquence", "Plus d'une semaine"],
        ['2. Modéré', 'Gêne interne', 'Du travail est à refaire', 'Deux à sept jours'],
        ['3. Fort', 'Un client ou un partenaire est lésé', "Une mauvaise décision ou une perte d'argent", 'Une journée'],
        ['4. Très fort', "L'activité ou des personnes sont en danger", "L'activité ou des personnes sont en danger", 'Moins de quatre heures']], start=L + 1):
        for j, x in enumerate(v, start=1): ec.cell(i, j, x)
    cadre(ec, L + 1, L + 4)
    mode_emploi(wb, ref, ["Faites remplir chaque ligne par le métier concerné. L'informatique et le responsable de la sécurité posent les questions, ils ne notent pas à sa place.",
        "Partez des conséquences décrites dans l'onglet Échelle, que vous pouvez adapter à vos propres seuils avant de commencer.",
        "Écrivez la raison de chaque note : elle permettra de savoir, à la prochaine revue, si le besoin a changé.",
        "La colonne « Besoin le plus fort » sert à trier les lignes. C, I et D indiquent les critères qui atteignent ce niveau.",
        "Si toutes les lignes sont à 4, l'échelle est trop vague : reprenez les seuils avec la direction.",
        "Les deux lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-04_besoins-de-securite.xlsx')

def feuille_de_route():
    ref = 'NP-REG-05'; wb = Workbook(); ws = wb.active; ws.title = 'Chantiers'; L, F = 5, 65
    bandeau(ws, 'Feuille de route de sécurité', ref, 0)
    entetes(ws, L, [('N°', 7), ('Chantier', 36), ('Axe de la stratégie', 28), ('Objectif, obligation ou risque visé', 36), ('Effet attendu', 11), ('Effort total (jours)', 11),
        ('Dépend de', 14), ('Date imposée', 13), ('Année 1 (jours)', 10), ('Année 2 (jours)', 10), ('Année 3 (jours)', 10), ('Jours à placer', 10),
        ("Coût d'achat (€)", 13), ('Coût annuel (€)', 13), ('Coût sur 3 ans (€)', 14), ('Priorité suggérée', 20), ('Responsable (fonction)', 22), ('État', 12)])
    a1, a2, a3 = 'Garantir la reprise des expéditions', 'Apporter la preuve de notre sécurité', 'Intégrer la sécurité aux projets'
    for i, v in enumerate([
        ['A', 'Second facteur sur tous les accès à distance', a1, 'Livrer en 24 heures', 'Fort', 10, '', '', 10, None, None],
        ['B', 'Sauvegardes isolées et testées', a1, 'Livrer en 24 heures', 'Fort', 25, '', '', 25, None, None],
        ['C', 'Plan de continuité des expéditions', a1, 'Livrer en 24 heures', 'Fort', 30, 'B', '', 30, None, None],
        ['D', 'Clauses de sécurité chez les fournisseurs essentiels', a2, 'Gagner deux grands clients', 'Moyen', 15, '', '', 15, None, None],
        ['E', 'Réseau du futur entrepôt', a3, 'Ouvrir un second entrepôt', 'Fort', 35, '', 'Début année 3', None, 35, None],
        ['F', 'Certification ISO 27001', a2, 'Gagner deux grands clients', 'Fort', 105, 'A, B, C', '', None, 25, 80],
        ['G', 'Surveillance des alertes par un prestataire', a1, 'Livrer en 24 heures', 'Moyen', 20, '', '', None, 20, None]], start=L + 1): exemple(ws, i, v)
    for r in range(L + 1, F + 1):
        ws[f'L{r}'] = f'=IF(F{r}="","",F{r}-SUM(I{r}:K{r}))'
        ws[f'O{r}'] = f'=IF(AND(M{r}="",N{r}=""),"",M{r}+3*N{r})'
        ws[f'P{r}'] = (f'=IF(OR(E{r}="",F{r}=""),"",IF(H{r}<>"","Date imposée",IF(E{r}="Fort",IF(F{r}<=Capacité!$B$6,"Lancer d\'abord","Découper en étapes"),'
                       f'IF(F{r}<=Capacité!$B$6,"Compléter l\'année","Attendre ou renoncer"))))')
        for c in 'MNO': ws[f'{c}{r}'].number_format = '#,##0'
    cadre(ws, L + 1, F); liste(ws, ['Fort', 'Moyen', 'Faible'], f'E{L+1}:E{F}'); liste(ws, ['À lancer', 'En cours', 'Terminé', 'En retard', 'Abandonné'], f'R{L+1}:R{F}')
    for v, coul in (("Lancer d'abord", 'CFF3F3'), ('Date imposée', 'FFD6C8'), ('Découper en étapes', 'FBEBC2'), ('Attendre ou renoncer', 'E7EAF0')):
        ws.conditional_formatting.add(f'P{L+1}:P{F}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=coul)))
    ws.conditional_formatting.add(f'L{L+1}:L{F}', CellIsRule(operator='lessThan', formula=['0'], fill=PatternFill('solid', fgColor='FFD6C8')))
    ws.auto_filter.ref = f'A{L}:R{F}'
    ca = wb.create_sheet('Capacité'); bandeau(ca, "Capacité de l'équipe", ref, 0)
    ca['A5'] = 'Part gardée pour les imprévus'; ca['B5'] = 0.2; ca['B5'].number_format = '0%'
    ca['A6'] = "Seuil d'un effort élevé (jours)"; ca['B6'] = 50
    entetes(ca, 8, [('Année', 34), ('Jours disponibles', 14), ('Jours à planifier au plus', 16), ('Jours planifiés', 14), ('Marge', 10), ('Constat', 26)]); ca.freeze_panes = None
    for k, col in enumerate('IJK'):
        r = 9 + k
        for j, v in enumerate([f'Année {k+1}', 100, f'=B{r}*(1-$B$5)', f'=SUM(Chantiers!{col}{L+1}:{col}{F})', f'=C{r}-D{r}', f'=IF(D{r}>B{r},"Impossible",IF(D{r}>C{r},"Réserve entamée","Réaliste"))'], start=1):
            ca.cell(r, j, v).border = BORD
    for v, coul in (('Impossible', 'FFD6C8'), ('Réserve entamée', 'FBEBC2'), ('Réaliste', 'D7F5E3')):
        ca.conditional_formatting.add('F9:F11', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=coul)))
    re_ = wb.create_sheet('Renoncements'); bandeau(re_, 'Ce que nous ne ferons pas', ref, 0)
    entetes(re_, 5, [('Chantier écarté ou reporté', 40), ('Raison', 44), ('Risque qui subsiste', 44), ('Accepté par (fonction)', 24), ('Date', 13), ('À réexaminer le', 14)])
    exemple(re_, 6, ['Salle informatique de secours', 'Coût trop élevé pour le besoin', "Redémarrage plus long en cas de sinistre du bâtiment", 'Direction générale', '', '']); cadre(re_, 6, 30)
    mode_emploi(wb, ref, ["Reliez chaque chantier à un objectif de l'entreprise, à une obligation ou à un risque du registre. Sinon, écartez-le.",
        "Comptez les jours de toutes les personnes concernées, métiers compris, et répartissez-les par année. La colonne « Jours à placer » doit finir à zéro.",
        "La priorité suggérée croise l'effet et l'effort. Elle prépare la discussion : les dépendances et les dates imposées peuvent la modifier.",
        "L'onglet Capacité compare les jours planifiés à ce que l'équipe peut fournir. Réglez-y la réserve et le seuil d'un effort élevé.",
        "Notez dans l'onglet Renoncements ce que vous ne ferez pas, avec le risque accepté et la personne qui l'accepte.",
        "Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-05_feuille-de-route.xlsx')

def inventaire_des_actifs():
    from datetime import date
    ref = 'NP-REG-06'; wb = Workbook(); ws = wb.active; ws.title = 'Informations'; L, F = 5, 155
    niv = ['Public', 'Interne', 'Confidentiel', 'Très confidentiel']; coul = (('Très confidentiel', 'FFD6C8'), ('Confidentiel', 'FBEBC2'), ('Interne', 'CFF3F3'))
    def teinte(w, plage):
        for v, c in coul: w.conditional_formatting.add(plage, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=c)))
    def dates(w, cols, fin):
        for c in cols:
            for r in range(L + 1, fin + 1): w[f'{c}{r}'].number_format = 'dd/mm/yyyy'
    bandeau(ws, 'Inventaire : informations et activités', ref, 0)
    entetes(ws, L, [('N°', 8), ('Information ou activité', 36), ('Propriétaire (fonction)', 24), ('Dépositaire', 22), ('Classification', 17), ('Supports qui la portent (n°)', 24), ('Catégorie de conservation', 26), ('Vérifié le', 12), ('À vérifier avant le', 13), ('Constat', 24)])
    for i, v in enumerate([['I-001', 'Planning des expéditions', 'Directeur des opérations', 'DSI', 'Interne', 'S-001, S-002', '', date(2026, 11, 16)],
        ['I-002', 'Grille tarifaire des clients', 'Directeur commercial', 'DSI', 'Confidentiel', 'S-003', 'Grilles tarifaires', date(2026, 11, 17)],
        ['I-003', 'Adresses de livraison', '', 'Éditeur du logiciel de tournées', 'Confidentiel', 'S-004', '', date(2026, 11, 20)]], start=L + 1): exemple(ws, i, v)
    dates(ws, 'HI', F)
    for r in range(L + 1, F + 1):
        ws[f'I{r}'] = f'=IF(H{r}="","",EDATE(H{r},12))'
        ws[f'J{r}'] = f'=IF(B{r}="","",IF(C{r}="","Propriétaire manquant",IF(E{r}="","Classification manquante",IF(H{r}="","Jamais vérifié",IF(I{r}<TODAY(),"Vérification en retard","À jour")))))'
    cadre(ws, L + 1, F); liste(ws, niv, f'E{L+1}:E{F}'); teinte(ws, f'E{L+1}:E{F}'); ws.auto_filter.ref = f'A{L}:J{F}'
    su = wb.create_sheet('Supports'); bandeau(su, 'Inventaire : supports', ref, 0)
    entetes(su, L, [('N°', 8), ('Support', 36), ('Type', 18), ('Emplacement ou hébergeur', 30), ('Propriétaire (fonction)', 24), ('Dépositaire', 22), ('N° de série ou version', 20), ('Chiffré', 10), ('Fin de support', 13), ('Statut', 14), ('Constat', 26)])
    for i, v in enumerate([['S-001', "Application d'expédition", 'Application', 'Serveur du siège', 'Directeur des opérations', 'DSI', '', 'Oui', date(2029, 12, 31), 'En service'],
        ['S-002', 'Tablettes des conducteurs (lot de 40)', 'Matériel', 'Camions', 'Directeur des opérations', 'DSI', 'Voir liste du parc', 'Oui', '', 'En service'],
        ['S-003', 'Serveur de fichiers', 'Matériel', 'Local technique du siège', 'DSI', 'DSI', '', 'Non', date(2027, 1, 31), 'En service'],
        ['S-004', 'Logiciel de tournées en ligne', 'Service en ligne', 'Hébergé par son éditeur', 'Directeur des opérations', 'Éditeur', '', '', '', 'À régulariser']], start=L + 1): exemple(su, i, v)
    dates(su, 'I', F)
    for r in range(L + 1, F + 1):
        su[f'K{r}'] = f'=IF(OR(B{r}="",J{r}="Retiré"),"",IF(E{r}="","Propriétaire manquant",IF(I{r}="","Fin de support à renseigner",IF(I{r}<TODAY(),"Support terminé",IF(I{r}<EDATE(TODAY(),6),"Fin dans moins de 6 mois","Pris en charge")))))'
    cadre(su, L + 1, F); liste(su, ['Application', 'Matériel', 'Service en ligne', 'Réseau', 'Local', 'Papier', 'Personne', 'Prestataire'], f'C{L+1}:C{F}'); liste(su, ['Oui', 'Non', 'Sans objet'], f'H{L+1}:H{F}')
    liste(su, ['En service', 'À régulariser', 'À retirer', 'Retiré'], f'J{L+1}:J{F}'); su.auto_filter.ref = f'A{L}:K{F}'
    al = PatternFill('solid', fgColor='FFD6C8')
    for w, c, vals in ((ws, 'J', ('Propriétaire manquant', 'Classification manquante', 'Jamais vérifié', 'Vérification en retard')), (su, 'K', ('Propriétaire manquant', 'Support terminé', 'Fin dans moins de 6 mois'))):
        for v in vals: w.conditional_formatting.add(f'{c}{L+1}:{c}{F}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=al))
    co = wb.create_sheet('Conservation'); G = 65; bandeau(co, 'Calendrier de conservation', ref, 0)
    entetes(co, L, [('Catégorie', 30), ('Propriétaire (fonction)', 24), ('Emplacement', 24), ('Point de départ', 28), ('Durée (années)', 10), ('Justification : loi, contrat, besoin', 40), ('À la fin', 20), ('Gel en cours', 10), ('Lot le plus ancien : point de départ', 18), ('Date de fin', 13), ('Constat', 22)])
    for i, v in enumerate([['Factures clients', 'Directeur financier', 'Logiciel comptable', "Clôture de l'exercice", 10, 'Code de commerce, art. L123-22', 'Destruction', 'Non', date(2016, 12, 31)],
        ['Contrats clients', 'Directeur commercial', "Coffre d'archives", 'Fin du contrat', 5, 'Délai pendant lequel un litige reste possible, à faire valider', 'Destruction', 'Oui', date(2020, 6, 30)],
        ['Grilles tarifaires', 'Directeur commercial', 'Serveur de fichiers', 'Remplacement par une nouvelle version', 3, "Besoin de l'activité", 'Destruction', 'Non', date(2025, 1, 1)]], start=L + 1): exemple(co, i, v)
    dates(co, 'IJ', G)
    for r in range(L + 1, G + 1):
        co[f'J{r}'] = f'=IF(OR(E{r}="",I{r}=""),"",EDATE(I{r},12*E{r}))'
        co[f'K{r}'] = f'=IF(J{r}="","",IF(H{r}="Oui","Gel : ne pas détruire",IF(J{r}<TODAY(),"Échu : à traiter","À conserver")))'
    cadre(co, L + 1, G); liste(co, ['Destruction', 'Archivage définitif', 'Décision du propriétaire'], f'G{L+1}:G{G}'); liste(co, ['Oui', 'Non'], f'H{L+1}:H{G}')
    for v, c in (('Gel : ne pas détruire', 'FFD6C8'), ('Échu : à traiter', 'FBEBC2')): co.conditional_formatting.add(f'K{L+1}:K{G}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=c)))
    mode_emploi(wb, ref, ["Commencez par l'onglet Informations : cinq lignes par responsable d'activité suffisent pour démarrer.",
        "Dans l'onglet Supports, inscrivez ce qui stocke, traite ou transporte ces informations, puis reportez les numéros dans la colonne prévue.",
        "Le propriétaire décide et répond de la protection. Le dépositaire applique. Indiquez des fonctions, pas des noms.",
        "Les colonnes Constat signalent un propriétaire absent, une vérification en retard ou un support bientôt abandonné par son éditeur.",
        "Dans l'onglet Conservation, faites valider les durées par un juriste ou un expert-comptable. Un gel suspend toute destruction.",
        "Ce fichier décrit vos points faibles : limitez-en l'accès.", "Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-06_inventaire-des-actifs.xlsx')

def registre_des_exigences():
    from datetime import date
    ref = 'NP-REG-07'; wb = Workbook(); ws = wb.active; ws.title = 'Exigences'; L, F = 5, 155
    bandeau(ws, 'Registre des exigences', ref, 0)
    entetes(ws, L, [('N°', 8), ('Texte', 28), ('Nature', 16), ('Article ou clause', 16), ("Ce qu'il demande, reformulé en une phrase", 44), ("S'applique ?", 12), ('Pourquoi', 34), ('Responsable (fonction)', 22),
        ('Mesure en place ou prévue', 36), ('État', 13), ('Preuve', 30), ('Échéance', 12), ('Revu le', 12), ('Constat', 26)])
    for i, v in enumerate([
        ['E-001', 'NIS2', 'Loi ou règlement', 'Art. 21, chaîne d\'approvisionnement', 'Les fournisseurs importants ont des exigences de sécurité écrites et suivies', 'À confirmer', "Activité d'expédition de colis, 300 salariés ; textes français attendus", 'Responsable des achats', 'Clause de sécurité dans les contrats', 'Partiel', '3 contrats signés sur 10', date(2027, 6, 30), date(2026, 12, 22)],
        ['E-002', 'Contrat du client A', 'Contrat', 'Annexe 3', "Tout incident touchant ses données lui est signalé sous 24 heures", 'Oui', 'Contrat signé en 2025', 'RSSI', "Procédure d'incident, numéro d'astreinte", 'Conforme', 'Procédure approuvée, test de mars', '', date(2026, 12, 22)],
        ['E-003', 'ISO 27001', 'Norme', 'A.5.9', "Un inventaire des actifs est tenu à jour, avec des propriétaires", 'Oui', 'Certification visée en année 3', 'RSSI', 'Inventaire (modèle NP-REG-06)', 'Conforme', 'Inventaire daté de novembre', '', date(2026, 12, 22)],
        ['E-004', 'DORA', 'Loi ou règlement', 'Art. 2', "Appliquer le règlement aux entités financières", 'Non', "L'entreprise n'est pas une entité financière et n'a pas de client financier", 'RSSI', '', '', '', '', date(2026, 12, 22)]], start=L + 1): exemple(ws, i, v)
    for r in range(L + 1, F + 1):
        for c in 'LM': ws[f'{c}{r}'].number_format = 'dd/mm/yyyy'
        ws[f'N{r}'] = (f'=IF(B{r}="","",IF(F{r}="","Applicabilité à étudier",IF(F{r}="Non",IF(G{r}="","Exclusion à justifier","Non applicable"),IF(H{r}="","Responsable manquant",'
            f'IF(J{r}="Conforme",IF(K{r}="","Preuve manquante","En ordre"),IF(L{r}="","Échéance à fixer",IF(L{r}<TODAY(),"En retard","En cours")))))))')
    cadre(ws, L + 1, F); nat = ['Loi ou règlement', 'Contrat', 'Norme', 'Guide', 'Règle interne']
    liste(ws, nat, f'C{L+1}:C{F}'); liste(ws, ['Oui', 'Non', 'À confirmer'], f'F{L+1}:F{F}'); liste(ws, ['Conforme', 'Partiel', 'Non conforme'], f'J{L+1}:J{F}'); ws.auto_filter.ref = f'A{L}:N{F}'
    for v, c in (('Applicabilité à étudier', 'FBEBC2'), ('Exclusion à justifier', 'FFD6C8'), ('Responsable manquant', 'FFD6C8'), ('Preuve manquante', 'FFD6C8'), ('Échéance à fixer', 'FBEBC2'), ('En retard', 'FFD6C8'), ('En ordre', 'D7F5E3')):
        ws.conditional_formatting.add(f'N{L+1}:N{F}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=c)))
    sy = wb.create_sheet('Synthèse'); bandeau(sy, 'Synthèse pour la direction', ref, 0)
    entetes(sy, L, [('Nature du texte', 28), ('Exigences applicables ou à confirmer', 18), ('Conformes', 13), ('Partielles', 13), ('Non conformes', 14), ('État à renseigner', 14), ('Part conforme', 13)]); sy.freeze_panes = None
    X = lambda c: f'Exigences!${c}${L+1}:${c}${F}'
    for k, n in enumerate(nat + ['Total']):
        r = L + 1 + k; sy.cell(r, 1, n)
        if n == 'Total':
            for c in 'BCDEF': sy[f'{c}{r}'] = f'=SUM({c}{L+1}:{c}{r-1})'
        else:
            sy[f'B{r}'] = f'=COUNTIFS({X("C")},A{r},{X("F")},"Oui")+COUNTIFS({X("C")},A{r},{X("F")},"À confirmer")'
            for c, e in (('C', 'Conforme'), ('D', 'Partiel'), ('E', 'Non conforme')): sy[f'{c}{r}'] = f'=COUNTIFS({X("C")},A{r},{X("F")},"Oui",{X("J")},"{e}")+COUNTIFS({X("C")},A{r},{X("F")},"À confirmer",{X("J")},"{e}")'
            sy[f'F{r}'] = f'=B{r}-C{r}-D{r}-E{r}'
        sy[f'G{r}'] = f'=IF(B{r}=0,"",C{r}/B{r})'; sy[f'G{r}'].number_format = '0%'
    cadre(sy, L + 1, L + 6)
    co = wb.create_sheet('Correspondances'); bandeau(co, 'Une mesure, plusieurs textes', ref, 0)
    entetes(co, L, [('Notre mesure', 40), ('NIS2, article 21 (domaine)', 34), ('ISO 27001, annexe A', 20), ('Autre texte ou client', 30), ('Exigence la plus stricte', 34), ('Preuve commune', 34)])
    for i, v in enumerate([['Second facteur sur les accès à distance', 'Authentification à plusieurs facteurs', 'A.8.5', 'Questionnaire du client A', '', 'Rapport mensuel des comptes'],
        ['Sauvegardes testées chaque trimestre', "Continuité d'activité", 'A.8.13', 'Contrat du client A : test annuel', 'Notre règle : chaque trimestre', 'Compte rendu de test'],
        ['Inventaire des actifs', 'Gestion des actifs', 'A.5.9', '', '', 'Inventaire daté'],
        ['Clauses chez les fournisseurs', "Chaîne d'approvisionnement", 'A.5.19, A.5.20', '', '', 'Contrats signés'],
        ['Session annuelle de sensibilisation', 'Hygiène informatique et formation', 'A.6.3', '', '', 'Liste des participants']], start=L + 1): exemple(co, i, v)
    cadre(co, L + 1, 60)
    ve = wb.create_sheet('Veille'); bandeau(ve, 'Journal de veille', ref, 0)
    entetes(ve, L, [('Date', 12), ('Texte ou information', 44), ('Source', 28), ('Sommes-nous concernés ?', 16), ('Conséquence pour nous', 40), ('Suite donnée, responsable', 34), ('À revoir le', 12)])
    exemple(ve, L + 1, [date(2026, 12, 15), 'Adoption définitive de la loi Résilience par le Parlement', 'Site du Sénat', 'À confirmer', "Décrets attendus ; note d'analyse déjà rédigée", 'RSSI : point au comité de direction', date(2027, 1, 31)])
    for r in range(L + 1, 61):
        for c in 'AG': ve[f'{c}{r}'].number_format = 'dd/mm/yyyy'
    cadre(ve, L + 1, 60); liste(ve, ['Oui', 'Non', 'À confirmer'], f'D{L+1}:D60')
    mode_emploi(wb, ref, ["Une ligne par exigence, reformulée en une phrase que l'on peut confier à une personne. Ne recopiez pas le texte des normes : il est protégé.",
        "Gardez aussi les textes qui ne vous concernent pas, avec la raison : la question reviendra.",
        "La colonne Constat signale une exclusion sans raison, une preuve absente ou une date dépassée.",
        "L'onglet Synthèse compte les exigences par nature de texte. Il sert au point avec la direction.",
        "L'onglet Correspondances relie chaque mesure aux textes auxquels elle répond, pour ne constituer la preuve qu'une fois.",
        "Vérifiez les articles dans les textes officiels, et demandez l'avis d'un juriste pour les questions d'interprétation.", "Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-07_registre-des-exigences.xlsx')

def registre_des_mesures():
    from datetime import date
    ref = 'NP-REG-08'; wb = Workbook(); ws = wb.active; ws.title = 'Mesures'; L, F = 5, 125
    bandeau(ws, 'Registre des mesures de sécurité', ref, 0)
    entetes(ws, L, [('N°', 8), ('Mesure', 34), ('Risque(s) visé(s)', 16), ('Objectif : le résultat attendu', 42), ('Moment', 13), ('Nature', 15), ('Responsable (fonction)', 22), ('Statut', 14),
        ('Tâche régulière', 28), ('Preuve attendue', 32), ('Dernière évaluation', 12), ('Conclusion', 14), ('Fréquence (mois)', 11), ('Prochaine évaluation', 12), ('Constat', 28)])
    for i, v in enumerate([
        ['M-001', 'Second facteur sur les accès à distance', 'R1', "Un mot de passe volé ne suffit pas pour entrer dans le réseau", 'Prévenir', 'Technique', 'DSI', 'En service', 'Contrôle mensuel des comptes couverts', 'Extrait daté des comptes', date(2026, 11, 30), 'Partielle', 6],
        ['M-002', 'Sauvegardes isolées et testées', 'R1', "Les expéditions redémarrent en moins de 24 heures", 'Corriger', 'Technique', 'DSI', 'En service', 'Test de restauration chaque trimestre', 'Compte rendu de test', date(2026, 10, 3), 'Efficace', 3],
        ['M-003', 'Rappel des fournisseurs avant tout changement de coordonnées bancaires', 'R7', 'Aucun changement appliqué sans confirmation par un moyen fiable', 'Prévenir', 'Organisation', 'Directeur financier', 'En service', 'Journal des rappels', 'Journal comparé aux changements', '', '', 6],
        ['M-004', "Lecture des alertes de sécurité", 'R1', "Une attaque est repérée dans la journée", 'Détecter', 'Organisation', '', 'Prévue', '', '', '', '', 6]], start=L + 1): exemple(ws, i, v)
    for r in range(L + 1, F + 1):
        for c in 'KN': ws[f'{c}{r}'].number_format = 'dd/mm/yyyy'
        ws[f'N{r}'] = f'=IF(OR(K{r}="",M{r}=""),"",EDATE(K{r},M{r}))'
        ws[f'O{r}'] = (f'=IF(OR(B{r}="",H{r}="Retirée"),"",IF(C{r}="","Aucun risque visé",IF(G{r}="","Responsable manquant",IF(H{r}<>"En service","À mettre en service",IF(J{r}="","Preuve à définir",'
            f'IF(K{r}="","Jamais évaluée",IF(N{r}<TODAY(),"Évaluation en retard",IF(L{r}="Efficace","En ordre","Correction à suivre"))))))))')
    cadre(ws, L + 1, F)
    for c, v in (('E', ['Prévenir', 'Détecter', 'Corriger', 'Dissuader']), ('F', ['Organisation', 'Personnes', 'Technique', 'Locaux']), ('H', ['Prévue', 'En cours', 'En service', 'Retirée']), ('L', ['Efficace', 'Partielle', 'Sous condition', 'Inefficace'])): liste(ws, v, f'{c}{L+1}:{c}{F}')
    ws.auto_filter.ref = f'A{L}:O{F}'
    def teintes(w, plage, couples):
        for v, c in couples: w.conditional_formatting.add(plage, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=c)))
    teintes(ws, f'O{L+1}:O{F}', (('Aucun risque visé', 'FFD6C8'), ('Responsable manquant', 'FFD6C8'), ('Preuve à définir', 'FFD6C8'), ('Évaluation en retard', 'FFD6C8'), ('Jamais évaluée', 'FBEBC2'), ('Correction à suivre', 'FBEBC2'), ('À mettre en service', 'E7EAF0'), ('En ordre', 'D7F5E3')))
    teintes(ws, f'L{L+1}:L{F}', (('Efficace', 'D7F5E3'), ('Partielle', 'FBEBC2'), ('Sous condition', 'FBEBC2'), ('Inefficace', 'FFD6C8')))
    co = wb.create_sheet('Couverture'); bandeau(co, 'Couverture : où sont les trous ?', ref, 0)
    entetes(co, L, [('Mesures en service', 24)] + [(m, 14) for m in ('Prévenir', 'Détecter', 'Corriger', 'Dissuader')] + [('Total', 12)]); co.freeze_panes = None
    for k, n in enumerate(['Organisation', 'Personnes', 'Technique', 'Locaux', 'Total']):
        r = L + 1 + k; co.cell(r, 1, n)
        for c in 'BCDE': co[f'{c}{r}'] = f'=SUM({c}{L+1}:{c}{r-1})' if n == 'Total' else f'=COUNTIFS(Mesures!$F${L+1}:$F${F},$A{r},Mesures!$E${L+1}:$E${F},{c}${L},Mesures!$H${L+1}:$H${F},"En service")'
        co[f'F{r}'] = f'=SUM(B{r}:E{r})'
    cadre(co, L + 1, L + 5); co.conditional_formatting.add(f'B{L+1}:E{L+4}', CellIsRule(operator='equal', formula=['0'], fill=PatternFill('solid', fgColor='FFD6C8')))
    ac = wb.create_sheet('Actions'); bandeau(ac, 'Actions correctives', ref, 0)
    entetes(ac, L, [('N°', 8), ('Mesure (n°)', 11), ('Constat', 38), ('Cause', 38), ('Action immédiate', 34), ('Action sur la cause', 34), ('Niveau de risque', 11), ('Responsable (fonction)', 20), ('Échéance', 12), ('Preuve de clôture', 32), ('Clôturée le', 12), ('Constat de suivi', 20)])
    exemple(ac, L + 1, ['A-001', 'M-001', 'Deux comptes de prestataires sans second facteur', "La procédure d'ouverture ne parle que des salariés", 'Suspendre puis rouvrir avec un second facteur', 'Ajouter les prestataires à la procédure', 'Élevé', 'DSI', date(2027, 1, 31), 'Extrait des comptes et procédure mise à jour', ''])
    for r in range(L + 1, 86):
        for c in 'IK': ac[f'{c}{r}'].number_format = 'dd/mm/yyyy'
        ac[f'L{r}'] = f'=IF(C{r}="","",IF(K{r}<>"",IF(J{r}="","Preuve manquante","Clôturée"),IF(OR(H{r}="",I{r}=""),"À attribuer",IF(I{r}<TODAY(),"En retard","En cours"))))'
    cadre(ac, L + 1, 85); liste(ac, ['Faible', 'Moyen', 'Élevé'], f'G{L+1}:G85'); teintes(ac, f'L{L+1}:L85', (('Preuve manquante', 'FFD6C8'), ('En retard', 'FFD6C8'), ('À attribuer', 'FBEBC2'), ('Clôturée', 'D7F5E3')))
    mode_emploi(wb, ref, ["Commencez par les mesures qui réduisent vos risques les plus élevés. Une vingtaine suffit au départ.",
        "Reprenez les numéros du registre des risques. Une mesure sans risque visé est à justifier ou à retirer.",
        "Écrivez l'objectif sans nommer d'outil : il servira de critère à l'évaluation.",
        "L'onglet Couverture compte les mesures en service par moment et par nature. Une case à zéro pose une question, elle ne crée pas une obligation.",
        "Une conclusion autre que « Efficace » appelle une ligne dans l'onglet Actions, avec la cause et pas seulement le constat.",
        "Les seuils et fréquences sont à adapter à vos risques. Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-08_registre-des-mesures.xlsx')

def calendrier_du_programme():
    ref = 'NP-REG-09'; wb = Workbook(); ws = wb.active; ws.title = 'Tâches'; L, F = 5, 65
    bandeau(ws, 'Calendrier du programme de sécurité', ref, 0)
    M = ['Janv', 'Févr', 'Mars', 'Avr', 'Mai', 'Juin', 'Juil', 'Août', 'Sept', 'Oct', 'Nov', 'Déc']; col = 'GHIJKLMNOPQR'
    entetes(ws, L, [('Tâche régulière', 40), ('Objectif ou exigence', 30), ('Responsable (fonction)', 22), ('Jours par fois', 9), ('Fois par an', 9), ('Jours par an', 9)] + [(m, 9) for m in M] + [('Constat', 24)])
    P = 'Prévu'
    for i, (t, o, resp, j, n, mois) in enumerate([
        ('Suivi des alertes et des écarts', 'Repérer une attaque dans la journée', 'RSSI', 1, 12, range(12)),
        ('Veille et réponses aux clients', 'Rester conforme, gagner les appels d\'offres', 'RSSI', 1, 12, range(12)),
        ('Point au comité de direction', 'Décisions et moyens', 'RSSI', 1.5, 4, (2, 5, 8, 11)),
        ('Revue des accès', 'Retirer les accès inutiles', 'RSSI et propriétaires', 1, 4, (1, 4, 7, 10)),
        ('Test de restauration', 'Redémarrer en moins de 24 heures', 'DSI et RSSI', 1, 4, (0, 3, 6, 9)),
        ('Revue des risques, des exigences et de la politique', 'ISO 27001 §8.2, §9.3', 'RSSI', 8, 1, (4,)),
        ('Session de sensibilisation', 'ISO 27001 A.6.3', 'RSSI et ressources humaines', 3, 2, (2, 8))], start=L + 1):
        exemple(ws, i, [t, o, resp, j, n, None] + [P if k in mois else None for k in range(12)])
    for r in range(L + 1, F + 1):
        ws[f'F{r}'] = f'=IF(OR(D{r}="",E{r}=""),"",D{r}*E{r})'
        ws[f'S{r}'] = f'=IF(A{r}="","",IF(C{r}="","Responsable manquant",IF(COUNTIF(G{r}:R{r},"Reporté")>1,"À présenter au comité",IF(COUNTA(G{r}:R{r})<>E{r},"Placer "&E{r}&" fois","Planifié"))))'
    cadre(ws, L + 1, F); liste(ws, ['Prévu', 'Fait', 'Reporté'], f'G{L+1}:R{F}')
    def t(w, plage, cs):
        for v, c in cs: w.conditional_formatting.add(plage, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=c)))
    t(ws, f'G{L+1}:R{F}', (('Prévu', 'CFF3F3'), ('Fait', 'D7F5E3'), ('Reporté', 'FFD6C8'))); t(ws, f'S{L+1}:S{F}', (('Responsable manquant', 'FFD6C8'), ('À présenter au comité', 'FFD6C8')))
    b = wb.create_sheet('Temps disponible'); bandeau(b, 'Combien de temps pour les projets ?', ref, 0)
    for r, (a, v) in enumerate([("Jours de travail de l'équipe sécurité par an", 90), ('Tâches régulières (calculé)', f'=SUM(Tâches!F{L+1}:F{F})'), ('Réserve pour les imprévus', 10), ('Jours restants pour les projets', '=B5-B6-B7')], start=5):
        b[f'A{r}'] = a; b[f'B{r}'] = v; b[f'A{r}'].border = b[f'B{r}'].border = BORD
    b['A8'].font = b['B8'].font = Font(bold=True); b.column_dimensions['A'].width = 48; b.column_dimensions['B'].width = 14
    b.conditional_formatting.add('B8', CellIsRule(operator='lessThan', formula=['0'], fill=PatternFill('solid', fgColor='FFD6C8')))
    entetes(b, 11, [("Projet de l'année", 48), ('Jours de l\'équipe sécurité', 14), ('Cumul', 12), ('Constat', 28)]); b.freeze_panes = None
    for i, v in enumerate([['Clauses de sécurité chez les fournisseurs', 10], ['Réseau du nouvel entrepôt', 10], ['Préparation de la certification', 8]], start=12): exemple(b, i, v)
    for r in range(12, 32):
        b[f'C{r}'] = f'=IF(B{r}="","",SUM(B$12:B{r}))'; b[f'D{r}'] = f'=IF(B{r}="","",IF(C{r}>$B$8,"Dépasse le temps disponible","Tient dans l\'année"))'
    cadre(b, 12, 31); t(b, 'D12:D31', (('Dépasse le temps disponible', 'FFD6C8'),))
    mode_emploi(wb, ref, ["Notez d'abord les tâches qui reviennent, avec leur durée réelle de l'an dernier.",
        "Placez chaque tâche dans l'année selon l'activité de l'entreprise : évitez les périodes de pointe, et préparez les décisions avant le budget.",
        "Dans l'onglet Temps disponible, indiquez les jours de l'équipe. Le reste s'affiche avant que vous acceptiez des projets.",
        "Au fil de l'année, remplacez « Prévu » par « Fait » ou « Reporté ». Un deuxième report remonte au comité.",
        "Classez les projets par priorité : ceux qui ne tiennent plus dans l'année sont signalés.", "Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-09_calendrier-du-programme.xlsx')

def registre_des_changements():
    from datetime import date
    ref = 'NP-REG-10'; wb = Workbook(); ws = wb.active; ws.title = 'Changements'; L, F = 5, 305
    bandeau(ws, 'Registre des changements', ref, 0)
    entetes(ws, L, [('N°', 8), ('Demandé le', 12), ('Ce qui change, et pourquoi', 42), ('Système touché', 24), ('Type', 12), ('Qui serait touché', 28), ('Testé avant ?', 11), ('Retour arrière : comment, en combien de temps', 40),
        ('Approuvé par (fonction)', 24), ('Approuvé le', 12), ('Réalisé le', 12), ('Résultat', 16), ('Vérifié par', 20), ('Constat', 28)])
    d = date
    for i, v in enumerate([
        ['C-001', d(2026, 11, 2), 'Comptes de huit intérimaires, avec une date de fin', 'Annuaire', 'Standard', 'Personne', 'Sans objet', 'Supprimer les comptes', '', '', d(2026, 11, 5), 'Réussi', 'DSI'],
        ['C-002', d(2026, 11, 3), "Nouvelle version de l'application : écran de statistiques", "Application d'expédition", 'Normal', 'Toutes les expéditions', 'Non', '', '', '', '', '', ''],
        ['C-003', d(2026, 11, 3), 'Correctif : faille exploitée selon le CERT-FR', 'Messagerie', 'Urgent', 'Tous les salariés, dix minutes', 'Oui', 'Revenir à la copie de 18 h, en trente minutes', '', '', d(2026, 11, 3), 'Réussi', 'DSI']], start=L + 1): exemple(ws, i, v)
    for r in range(L + 1, F + 1):
        for c in 'BJK': ws[f'{c}{r}'].number_format = 'dd/mm/yyyy'
        ws[f'N{r}'] = (f'=IF(C{r}="","",IF(E{r}="","Type à choisir",IF(AND(E{r}<>"Standard",H{r}=""),"Retour arrière à écrire",IF(AND(E{r}<>"Standard",I{r}=""),IF(K{r}<>"",IF(E{r}="Urgent","Examen après coup à faire","Réalisé sans accord"),"En attente d\'accord"),'
            f'IF(K{r}="","À réaliser",IF(L{r}="","Résultat à noter",IF(M{r}="","À vérifier","Clôturé")))))))')
    cadre(ws, L + 1, F); liste(ws, ['Standard', 'Normal', 'Majeur', 'Urgent'], f'E{L+1}:E{F}'); liste(ws, ['Oui', 'Non', 'Sans objet'], f'G{L+1}:G{F}'); liste(ws, ['Réussi', 'Partiel', 'Retour arrière'], f'L{L+1}:L{F}'); ws.auto_filter.ref = f'A{L}:N{F}'
    for v, c in (('Réalisé sans accord', 'FFD6C8'), ('Retour arrière à écrire', 'FFD6C8'), ('Examen après coup à faire', 'FBEBC2'), ('Type à choisir', 'FBEBC2'), ('Clôturé', 'D7F5E3')):
        ws.conditional_formatting.add(f'N{L+1}:N{F}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=c)))
    ty = wb.create_sheet('Types et bilan'); bandeau(ty, 'Types de changement', ref, 0)
    entetes(ty, L, [('Type', 14), ('Définition', 46), ('Qui approuve', 44), ('Nombre', 10), ('Part', 9), ('Retours arrière', 11)]); ty.freeze_panes = None
    for k, v in enumerate([['Standard', 'Courant, sans risque notable, méthode approuvée une fois pour toutes', "Personne ; une trace suffit"], ['Normal', "Peut toucher une activité, retour arrière possible", "[Responsable de l'activité et DSI]"],
        ['Majeur', 'Touche une activité essentielle, ou retour arrière impossible', '[Direction, après avis des services concernés]'], ['Urgent', 'Ne peut pas attendre : panne ou faille exploitée', "[Personne désignée, tout de suite ; examen complet sous cinq jours]"]]):
        r = L + 1 + k
        for j, x in enumerate(v, start=1): ty.cell(r, j, x)
        ty[f'D{r}'] = f'=COUNTIF(Changements!$E${L+1}:$E${F},A{r})'; ty[f'E{r}'] = f'=IF(SUM($D${L+1}:$D${L+4})=0,"",D{r}/SUM($D${L+1}:$D${L+4}))'; ty[f'E{r}'].number_format = '0%'
        ty[f'F{r}'] = f'=COUNTIFS(Changements!$E${L+1}:$E${F},A{r},Changements!$L${L+1}:$L${F},"Retour arrière")'
    cadre(ty, L + 1, L + 4)
    mode_emploi(wb, ref, ["Une ligne par changement, y compris les changements standards et urgents.",
        "Complétez l'onglet « Types et bilan » avec les personnes qui approuvent chez vous.",
        "Le retour arrière s'écrit avant l'accord. S'il est impossible, classez le changement comme majeur.",
        "La colonne Constat signale un changement réalisé sans accord ou un changement urgent à examiner après coup.",
        "Surveillez la part des changements urgents : si elle monte, cherchez pourquoi.", "Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-10_registre-des-changements.xlsx')

def plan_de_sensibilisation():
    from datetime import date
    ref = 'NP-REG-11'; wb = Workbook(); ws = wb.active; ws.title = 'Publics et gestes'; L, F = 5, 45
    def t(w, plage, cs):
        for v, c in cs: w.conditional_formatting.add(plage, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=c)))
    bandeau(ws, 'Plan de sensibilisation', ref, 0)
    entetes(ws, L, [('Public', 26), ('Effectif', 10), ('Ce qui peut arriver', 36), ('Geste attendu', 44), ('Comment on le mesure', 38), ('Relais dans le service (fonction)', 26), ('Actions prévues', 11), ('Constat', 26)])
    for i, v in enumerate([
        ['Tous, avec messagerie', 180, 'Un message piégé', 'Le signaler avec le bouton, sans le transférer', 'Part de signalements, délai du premier', 'Responsables de service'],
        ['Conducteurs et agents de quai', 120, "Tablette perdue, inconnu sur le site", "Appeler dans l'heure ; accompagner l'inconnu à l'accueil", "Délai entre la perte et l'appel", "Chefs d'équipe"],
        ['Comptabilité', 6, 'Fausse demande de virement', 'Confirmer au numéro du dossier fournisseur', 'Rappels comparés aux nouveaux RIB', 'Directeur financier'],
        ['Support informatique', 4, 'Faux salarié demandant un mot de passe', "Vérifier l'identité par le responsable", 'Contrôle de dix demandes par trimestre', 'DSI'],
        ['Direction', 7, 'Décision prise sous pression', 'Accepter d\'être rappelée', 'Participation à la formation', 'Directeur général']], start=L + 1): exemple(ws, i, v)
    for r in range(L + 1, F + 1):
        ws[f'G{r}'] = f'=IF(A{r}="","",COUNTIF(Actions!B$6:B$125,A{r}))'
        ws[f'H{r}'] = f'=IF(A{r}="","",IF(D{r}="","Geste à écrire",IF(E{r}="","Mesure à définir",IF(G{r}=0,"Aucune action prévue","En ordre"))))'
    cadre(ws, L + 1, F); t(ws, f'H{L+1}:H{F}', (('Geste à écrire', 'FFD6C8'), ('Aucune action prévue', 'FFD6C8'), ('Mesure à définir', 'FBEBC2'), ('En ordre', 'D7F5E3')))
    ac = wb.create_sheet('Actions'); bandeau(ac, "Actions de l'année", ref, 0)
    entetes(ac, L, [('Date prévue', 13), ('Public', 30), ('Action et format', 46), ('Durée (minutes)', 10), ('Animée par (fonction)', 24), ('Personnes attendues', 11), ('Personnes présentes', 11), ('Participation', 12), ('Réalisée le', 13), ('Constat', 18)])
    for i, v in enumerate([
        [date(2027, 3, 16), 'Tous, avec messagerie', 'Rappel en réunion de service et essai du bouton', 5, 'Responsables de service', 180, '', None, ''],
        [date(2027, 5, 11), 'Conducteurs et agents de quai', 'Causerie à la prise de poste, affiche près des scanners', 5, "Chefs d'équipe", 120, '', None, ''],
        [date(2027, 6, 8), 'Comptabilité', 'Atelier : vérifier un changement de RIB', 60, 'RSSI', 6, '', None, ''],
        [date(2027, 9, 21), 'Direction', 'Formation et mise en situation', 120, 'Intervenant externe', 7, '', None, '']], start=L + 1): exemple(ac, i, v)
    for r in range(L + 1, 126):
        for c in 'AI': ac[f'{c}{r}'].number_format = 'dd/mm/yyyy'
        ac[f'H{r}'] = f'=IF(OR(F{r}="",F{r}=0,G{r}=""),"",G{r}/F{r})'; ac[f'H{r}'].number_format = '0%'
        ac[f'J{r}'] = f'=IF(C{r}="","",IF(I{r}<>"","Réalisée",IF(A{r}="","À dater",IF(A{r}<TODAY(),"En retard","Prévue"))))'
    cadre(ac, L + 1, 125); t(ac, f'J{L+1}:J125', (('En retard', 'FFD6C8'), ('À dater', 'FBEBC2'), ('Réalisée', 'D7F5E3')))
    from openpyxl.worksheet.datavalidation import DataValidation
    dv = DataValidation(type='list', formula1=f"='Publics et gestes'!$A${L+1}:$A${F}", allow_blank=True); ac.add_data_validation(dv); dv.add(f'B{L+1}:B125')
    si = wb.create_sheet('Simulations'); bandeau(si, 'Simulations : la réaction compte plus que le clic', ref, 0)
    entetes(si, L, [('Date', 13), ('Thème du message', 34), ('Difficulté', 12), ('Destinataires', 12), ('Ont cliqué', 10), ('Ont signalé', 10), ('Premier signalement (minutes)', 14), ('Taux de clic', 10), ('Taux de signalement', 13), ('Lecture', 34)])
    for i, v in enumerate([[date(2026, 3, 10), 'Livraison bloquée', 'Moyenne', 180, 32, 9, 180], [date(2026, 10, 6), 'Document partagé', 'Moyenne', 180, 20, 72, 6]], start=L + 1): exemple(si, i, v)
    for r in range(L + 1, 46):
        si[f'A{r}'].number_format = 'dd/mm/yyyy'
        for c, n in (('H', 'E'), ('I', 'F')): si[f'{c}{r}'] = f'=IF(OR(D{r}="",D{r}=0,{n}{r}=""),"",{n}{r}/D{r})'; si[f'{c}{r}'].number_format = '0%'
        si[f'J{r}'] = f'=IF(OR(H{r}="",I{r}=""),"",IF(I{r}>H{r},"Plus de signalements que de clics","Signalement à renforcer"))'
    cadre(si, L + 1, 45); liste(si, ['Facile', 'Moyenne', 'Difficile'], f'C{L+1}:C45'); t(si, f'J{L+1}:J45', (('Plus de signalements que de clics', 'D7F5E3'), ('Signalement à renforcer', 'FBEBC2')))
    mode_emploi(wb, ref, ["Commencez par l'onglet « Publics et gestes » : deux ou trois gestes par public et par an, pas davantage.",
        "Planifiez ensuite les actions. Choisissez le public dans la liste, pour que chaque ligne sans action soit signalée.",
        "Utilisez les réunions qui existent déjà et pensez aux personnes sans messagerie.",
        "Dans l'onglet Simulations, ne comparez que des messages de même difficulté. N'inscrivez jamais de nom.",
        "Avant une simulation, vérifiez vos obligations envers les salariés et leurs représentants.",
        "Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-11_plan-de-sensibilisation.xlsx')

def registre_des_fournisseurs():
    from datetime import date
    ref = 'NP-REG-12'; wb = Workbook(); ws = wb.active; ws.title = 'Fournisseurs'; L, F = 5, 255
    def t(w, plage, cs):
        for v, c in cs: w.conditional_formatting.add(plage, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=c)))
    bandeau(ws, 'Registre des fournisseurs', ref, 0)
    entetes(ws, L, [('Fournisseur', 26), ('Service rendu', 32), ('Responsable du contrat (fonction)', 24), ('Arrêt supportable', 14), ('Informations confiées', 15), ('Accès', 16), ('Niveau', 12), ("S'appuie sur (sous-traitants)", 30), ('Contact d\'urgence', 22),
        ('Dernière revue', 12), ('Prochaine revue', 12), ('Preuve la plus récente', 28), ('Valable jusqu\'au', 12), ('Fin du contrat', 12), ('Préavis (jours)', 9), ('Décider avant le', 12), ('Constat', 30)])
    d = date
    for i, v in enumerate([
        ['Éditeur A', "Application d'expédition", 'Directeur des opérations', "Moins d'un jour", 'Confidentielles', 'À distance', None, 'Hébergeur H', '[numéro]', d(2026, 9, 15), None, 'Compte rendu de restauration', d(2027, 9, 1), d(2027, 12, 31), 60],
        ['Société M', 'Maintenance informatique', 'DSI', 'Un à cinq jours', 'Confidentielles', 'Administration', None, '', '[numéro]', d(2026, 3, 10), None, 'Questionnaire', d(2027, 3, 10), d(2027, 6, 30), 90],
        ['Éditeur B', 'Paie en ligne', 'Directeur financier', 'Un à cinq jours', 'Confidentielles', 'Aucun', None, 'Hébergeur H', '[numéro]', d(2026, 6, 2), None, 'Rapport SOC 1 type 2', d(2027, 5, 31), d(2028, 5, 31), 90],
        ['Agence I', 'Intérim', 'Ressources humaines', 'Un à cinq jours', 'Internes', 'Locaux', None, '', '', d(2026, 5, 5), None, 'Certificat', d(2026, 10, 20), d(2027, 12, 31), 30],
        ['Fournitures F', 'Emballages', 'Achats', 'Plus de cinq jours', 'Aucune', 'Aucun', None, '', '', '', None, '', '', d(2027, 12, 31), 30]], start=L + 1): exemple(ws, i, v)
    for r in range(L + 1, F + 1):
        for c in 'JKMNP': ws[f'{c}{r}'].number_format = 'dd/mm/yyyy'
        ws[f'G{r}'] = f'=IF(OR(A{r}="",D{r}="",E{r}="",F{r}=""),"",IF(OR(D{r}="Moins d\'un jour",F{r}="Administration"),"Essentiel",IF(OR(E{r}="Confidentielles",F{r}="Locaux",F{r}="À distance"),"Important","Courant")))'
        ws[f'K{r}'] = f'=IF(OR(J{r}="",G{r}="",G{r}="Courant"),"",EDATE(J{r},IF(G{r}="Essentiel",6,12)))'
        ws[f'P{r}'] = f'=IF(OR(N{r}="",O{r}=""),"",N{r}-O{r})'
        ws[f'Q{r}'] = (f'=IF(A{r}="","",IF(C{r}="","Responsable manquant",IF(G{r}="","À classer",IF(G{r}="Courant","En ordre",IF(AND(G{r}="Essentiel",I{r}=""),"Contact d\'urgence manquant",IF(J{r}="","Jamais évalué",'
            f'IF(K{r}<TODAY(),"Revue en retard",IF(AND(M{r}<>"",M{r}<TODAY()),"Preuve expirée",IF(AND(P{r}<>"",N(P{r})-TODAY()<=90),"Fin de contrat à décider","En ordre")))))))))')
    cadre(ws, L + 1, F)
    for c, v in (('D', ["Moins d'un jour", 'Un à cinq jours', 'Plus de cinq jours']), ('E', ['Aucune', 'Internes', 'Confidentielles']), ('F', ['Aucun', 'Locaux', 'À distance', 'Administration'])): liste(ws, v, f'{c}{L+1}:{c}{F}')
    ws.auto_filter.ref = f'A{L}:Q{F}'; t(ws, f'G{L+1}:G{F}', (('Essentiel', 'FFD6C8'), ('Important', 'FBEBC2'), ('Courant', 'D7F5E3')))
    t(ws, f'Q{L+1}:Q{F}', (('Responsable manquant', 'FFD6C8'), ("Contact d'urgence manquant", 'FFD6C8'), ('Revue en retard', 'FFD6C8'), ('Preuve expirée', 'FFD6C8'), ('Jamais évalué', 'FBEBC2'), ('À classer', 'FBEBC2'), ('Fin de contrat à décider', 'FBEBC2'), ('En ordre', 'D7F5E3')))
    co = wb.create_sheet('Points communs'); bandeau(co, 'Qui se cache derrière plusieurs fournisseurs ?', ref, 0)
    entetes(co, L, [('Sous-traitant', 30), ('Nombre de vos fournisseurs qui en dépendent', 20), ('Constat', 34), ('Décision ou plan de secours', 50)])
    exemple(co, L + 1, ['Hébergeur H', None, None, 'Présenté au comité ; bons papier prêts pour les expéditions'])
    for r in range(L + 1, 36):
        co[f'B{r}'] = f'=IF(A{r}="","",COUNTIF(Fournisseurs!H${L+1}:H${F},"*"&A{r}&"*"))'; co[f'C{r}'] = f'=IF(A{r}="","",IF(B{r}>1,"Concentration à présenter","Pas de point commun"))'
    cadre(co, L + 1, 35); t(co, f'C{L+1}:C35', (('Concentration à présenter', 'FBEBC2'),))
    so = wb.create_sheet('Plans de sortie'); bandeau(so, 'Plans de sortie des fournisseurs essentiels', ref, 0)
    entetes(so, L, [('Fournisseur', 26), ('Données à récupérer, format', 34), ('Autres solutions repérées', 30), ('Temps pour changer (jours)', 12), ('Comment travailler pendant ce temps', 36), ('Dernier essai d\'exportation', 13), ('Résultat', 32), ('Constat', 26)])
    exemple(so, L + 1, ['Éditeur A', 'Commandes, clients, historique : CSV', 'Solution X, solution Y', 180, 'Bons papier, puis tableur', d(2026, 9, 20), 'Historique limité à deux ans : corrigé'])
    for r in range(L + 1, 36):
        so[f'F{r}'].number_format = 'dd/mm/yyyy'; so[f'H{r}'] = f'=IF(A{r}="","",IF(F{r}="","Exportation jamais essayée",IF(EDATE(F{r},12)<TODAY(),"Essai à refaire",IF(C{r}="","Alternative à chercher","En ordre"))))'
    cadre(so, L + 1, 35); t(so, f'H{L+1}:H35', (('Exportation jamais essayée', 'FFD6C8'), ('Essai à refaire', 'FFD6C8'), ('Alternative à chercher', 'FBEBC2'), ('En ordre', 'D7F5E3')))
    mode_emploi(wb, ref, ["Partez de la liste des fournisseurs payés dans l'année, puis ajoutez les outils gratuits utilisés par les services.",
        "Remplissez l'arrêt supportable, les informations et l'accès : le niveau se calcule. Vous pouvez le remplacer à la main, en notant pourquoi.",
        "La revue revient tous les six mois pour un fournisseur essentiel, tous les douze mois pour un fournisseur important.",
        "La colonne « Décider avant le » tient compte du préavis. L'alerte apparaît 90 jours avant.",
        "Écrivez les sous-traitants toujours de la même façon, pour que l'onglet Points communs les retrouve.",
        "Ce registre ne remplace pas le registre d'informations exigé par DORA, dont le format est imposé.", "Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-12_registre-des-fournisseurs.xlsx')

def tableau_de_bord():
    ref = 'NP-REG-13'; wb = Workbook(); L, F = 5, 25; M = ['Janv', 'Févr', 'Mars', 'Avr', 'Mai', 'Juin', 'Juil', 'Août', 'Sept', 'Oct', 'Nov', 'Déc']
    def t(w, plage, cs):
        for v, c in cs: w.conditional_formatting.add(plage, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=c)))
    sy = wb.active; sy.title = 'Synthèse'; bandeau(sy, 'Tableau de bord de la sécurité', ref, 0)
    entetes(sy, L, [('Point de vue', 22), ('Indicateur', 44), ('Unité', 12), ('Dernière valeur', 11), ('Valeur précédente', 11), ('Évolution', 14), ('Cible', 9), ("Seuil d'alerte", 9), ('État', 16), ('Ce que cela signifie, et la suite', 60)])
    de = wb.create_sheet('Indicateurs'); bandeau(de, 'Définition des indicateurs', ref, 0)
    entetes(de, L, [('N°', 7), ('Indicateur', 44), ('Point de vue', 22), ('Famille', 10), ('Unité', 12), ('Le bon sens', 13), ('Cible', 9), ("Seuil d'alerte", 10), ('Source', 32), ('Répond du résultat (fonction)', 24), ("Réaction en cas d'alerte", 44), ('Constat', 24)])
    me = wb.create_sheet('Mesures'); bandeau(me, "Relevés de l'année", ref, 0)
    entetes(me, L, [('N°', 7), ('Indicateur', 44)] + [(m, 8) for m in M] + [('Constat', 24)])
    ex = [
        ['I-01', 'Temps de remise en service constaté au dernier test', 'Fonctionnement interne', 'KPI', 'heures', 'Plus bas', 24, 24, 'Compte rendu de test', 'DSI', 'Nouveau test sous 30 jours', [31, None, None, 27, None, None, 24, None, None, 20]],
        ['I-02', 'Applications essentielles sans copie isolée', 'Fonctionnement interne', 'KRI', 'sur 5', 'Plus bas', 0, 1, 'Inventaire', 'DSI', 'Date de couverture présentée au comité', [5, 5, 4, 4, 3, 3, 3, 2, 2, 2]],
        ['I-03', 'Comptes distants avec second facteur', 'Fonctionnement interne', 'KCI', 'sur 42', 'Plus haut', 42, 40, 'Annuaire', 'DSI', 'Suspendre les comptes non couverts', [30, 30, 33, 36, 36, 38, 38, 38, 40, 40]],
        ['I-04', 'Appareils sans mise à jour récente', 'Fonctionnement interne', 'KRI', '%', 'Plus bas', 5, 10, 'Outil de gestion du parc', 'DSI', 'Chercher la cause sous une semaine', [4, 5, 6, 8, 12, 7, 5, 4, 4, 4]],
        ['I-05', 'Délai de réponse aux questionnaires des clients', 'Clients', 'KPI', 'jours', 'Plus bas', 10, 15, 'Suivi commercial', 'Directrice commerciale', 'Réunir le dossier type', [None, None, 24, None, None, 16, None, None, 12]],
        ['I-06', "Heures d'interruption dues à un incident, cumul de l'année", 'Finances', 'KPI', 'heures', 'Plus bas', 24, 48, 'Registre des incidents', 'Directeur des opérations', 'Analyse présentée au comité', [0, 0, 1, 1, 3, 3, 4, 4, 6, 6]],
        ['I-07', 'Fonctions essentielles avec un remplaçant formé', 'Compétences', 'KPI', 'sur 6', 'Plus haut', 6, 4, 'Ressources humaines', 'Directeur général', 'Désigner et former', [2, 2, 2, 3, 3, 3, 3, 3, 4, 4]]]
    for i, v in enumerate(ex, start=L + 1): exemple(de, i, v[:11]); exemple(me, i, [None, None] + v[11])
    for r in range(L + 1, F + 1):
        de[f'L{r}'] = f'=IF(B{r}="","",IF(J{r}="","Responsable manquant",IF(OR(G{r}="",H{r}=""),"Cible ou seuil à fixer",IF(K{r}="","Réaction à écrire","Complet"))))'
        me[f'A{r}'] = f'=IF(Indicateurs!A{r}="","",Indicateurs!A{r})'; me[f'B{r}'] = f'=IF(Indicateurs!B{r}="","",Indicateurs!B{r})'
        g = f'Mesures!C{r}:N{r}'; n = f'COUNT({g})'
        me[f'O{r}'] = f'=IF(B{r}="","",IF(COUNT(C{r}:N{r})=0,"Aucun relevé",IF(COUNT(C{r}:N{r})<3,"Point de départ à établir","Suivi")))'
        for c, k in (('A', 'C'), ('B', 'B'), ('C', 'E')): sy[f'{c}{r}'] = f'=IF(Indicateurs!{k}{r}="","",Indicateurs!{k}{r})'
        for c, k in (('G', 'G'), ('H', 'H')): sy[f'{c}{r}'] = f'=IF(Indicateurs!{k}{r}="","",Indicateurs!{k}{r})'
        # Dernier relevé, puis le dernier avant lui : les mois sans mesure sont ignorés.
        sy[f'D{r}'] = f'=IF({n}=0,"",INDEX({g},MATCH(9E+99,{g})))'
        sy[f'E{r}'] = f'=IF({n}<2,"",LOOKUP(9E+99,Mesures!C{r}:INDEX({g},MATCH(9E+99,{g})-1)))'
        b = f'Indicateurs!F{r}="Plus haut"'
        sy[f'F{r}'] = f'=IF(OR(D{r}="",E{r}=""),"",IF(D{r}=E{r},"Stable",IF(({b})=(D{r}>E{r}),"S\'améliore","Se dégrade")))'
        sy[f'I{r}'] = f'=IF(OR(D{r}="",G{r}="",H{r}=""),"",IF({b},IF(D{r}>=G{r},"Cible atteinte",IF(D{r}<H{r},"Alerte","À surveiller")),IF(D{r}<=G{r},"Cible atteinte",IF(D{r}>H{r},"Alerte","À surveiller"))))'
    for i, x in enumerate(['Objectif tenu. Prochain test en janvier.', 'Deux applications restent exposées. Couverture prévue en mars.', 'Deux comptes de prestataires. Échéance : 31 janvier.', 'Situation normale depuis juillet.', 'En progrès. Le dossier type est prêt.', "Aucun arrêt long cette année.", "Deux fonctions sans remplaçant, dont l'administration des sauvegardes."], start=L + 1): exemple(sy, i, [None] * 9 + [x])
    for w, a, z in ((sy, L + 1, F), (de, L + 1, F), (me, L + 1, F)): cadre(w, a, z)
    liste(de, ['Finances', 'Clients', 'Fonctionnement interne', 'Compétences'], f'C{L+1}:C{F}'); liste(de, ['KPI', 'KRI', 'KCI'], f'D{L+1}:D{F}'); liste(de, ['Plus haut', 'Plus bas'], f'F{L+1}:F{F}')
    t(sy, f'I{L+1}:I{F}', (('Alerte', 'FFD6C8'), ('À surveiller', 'FBEBC2'), ('Cible atteinte', 'D7F5E3'))); t(sy, f'F{L+1}:F{F}', (('Se dégrade', 'FFD6C8'), ("S'améliore", 'D7F5E3')))
    t(de, f'L{L+1}:L{F}', (('Responsable manquant', 'FFD6C8'), ('Cible ou seuil à fixer', 'FBEBC2'), ('Réaction à écrire', 'FBEBC2'), ('Complet', 'D7F5E3')))
    mode_emploi(wb, ref, ["Définissez d'abord les indicateurs, dix au maximum pour une direction. L'onglet accepte vingt lignes.",
        "« Le bon sens » dit si la valeur doit monter ou descendre. L'alerte se déclenche au-delà du seuil, dans le mauvais sens.",
        "Chaque mois, notez les valeurs dans l'onglet Mesures. Un mois sans mesure reste vide : n'y mettez pas zéro.",
        "Pour un pourcentage, écrivez 95 et non 0,95. Pour un petit nombre, préférez l'unité « sur 42 » au pourcentage.",
        "Dans la Synthèse, écrivez vous-même ce que le chiffre signifie. Aucune formule ne le fera à votre place.",
        "Établissez trois relevés avant de fixer une cible définitive.", "Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-13_tableau-de-bord.xlsx')

def calculateur():
    ref = 'NP-REG-14'; wb = Workbook(); L = 5
    sy = wb.active; sy.title = 'Comparaison'; bandeau(sy, "Calculateur de business case", ref, 0)
    entetes(sy, L, [('Code', 8), ('Option', 34), ('Argent à dépenser, 3 ans', 14), ('Jours internes, 3 ans', 12), ('Coût complet, 3 ans', 14), ('Coût par an', 12), ('Part de la perte évitée', 12), ('Perte évitée par an : favorable', 14), ('Perte évitée par an : centrale', 14), ('Perte évitée par an : défavorable', 14), ('ROSI, hypothèse centrale', 13), ("Équilibre : un incident tous les … ans", 15), ('Lecture', 34), ('Ce que le calcul ne dit pas', 48)])
    co = wb.create_sheet('Coûts'); bandeau(co, 'Coûts sur trois ans', ref, 0)
    entetes(co, L, [('Option', 9), ('Poste', 40), ('Nature', 16), ('Année 1', 11), ('Année 2', 11), ('Année 3', 11), ('Total en euros', 14), ('Source du chiffre', 40), ('Constat', 22)])
    hy = wb.create_sheet('Hypothèses'); bandeau(hy, 'Hypothèses', ref, 0)
    entetes(hy, L, [('Hypothèse', 34), ("Coût d'un incident", 16), ('Un incident tous les … ans', 16), ('Perte attendue par an', 16), ("D'où vient ce chiffre ?", 46), ('Validé par (fonction)', 26)])
    for i, v in enumerate([['Favorable', 60000, 10, None, 'Arrêt court, un seul site', 'Directeur financier'], ['Centrale', 120000, 5, None, 'Coûts constatés lors du dernier incident', 'Directeur financier'], ['Défavorable', 240000, 3, None, 'Arrêt long pendant le pic de livraisons', 'Directeur des opérations']], start=L + 1):
        exemple(hy, i, v); hy[f'D{i}'] = f'=IF(OR(B{i}="",C{i}="",C{i}=0),"",B{i}/C{i})'
    cadre(hy, L + 1, L + 3)
    J = L + 6; hy[f'A{J}'] = "Coût d'une journée interne, en euros"; hy[f'A{J}'].font = Font(name='Calibri', bold=True); exemple(hy, J, [None, 400, None, None, 'Direction financière', 'Directeur financier']); cadre(hy, J, J)
    ex = [['B', 'Mise en service', 'Argent', 3000, 0, 0, None, 'Devis'], ['B', 'Abonnement', 'Argent', 6000, 6000, 6000, None, 'Devis'], ['B', 'Lecture des alertes', 'Temps (jours)', 30, 30, 30, None, 'Estimation de la DSI'],
          ['C', 'Mise en service', 'Argent', 5000, 0, 0, None, 'Devis'], ['C', 'Abonnement', 'Argent', 15000, 15000, 15000, None, 'Devis'], ['C', 'Installation, suivi du prestataire', 'Temps (jours)', 11, 7, 7, None, "Bilan de l'essai"],
          ['D', 'Mise en service', 'Argent', 3000, 0, 0, None, 'Devis'], ['D', 'Abonnement', 'Argent', 8000, 8000, 8000, None, 'Devis'], ['D', 'Installation, suivi du prestataire', 'Temps (jours)', 5, 5, 5, None, "Bilan de l'essai"]]
    F = 45
    for i, v in enumerate(ex, start=L + 1): exemple(co, i, v)
    for r in range(L + 1, F + 1):
        co[f'G{r}'] = f'=IF(OR(A{r}="",C{r}=""),"",SUM(D{r}:F{r})*IF(C{r}="Argent",1,Hypothèses!$B${J}))'
        co[f'I{r}'] = f'=IF(B{r}="","",IF(OR(A{r}="",C{r}=""),"Option ou nature manquante",IF(COUNT(D{r}:F{r})<3,"Année à compléter",IF(H{r}="","Source manquante","Complet"))))'
    cadre(co, L + 1, F); liste(co, list('ABCDE'), f'A{L+1}:A{F}'); liste(co, ['Argent', 'Temps (jours)'], f'C{L+1}:C{F}')
    op = [['A', 'Ne rien changer', 0, "Les alertes de nuit et de week-end restent sans lecture."], ['B', 'Outil suivi en interne', 0.33, "Aucune lecture la nuit. Il faut trouver 30 jours par an."], ['C', 'Prestataire, tout le parc', 2 / 3, "Répond à l'exigence d'un client visé, contrat non signé."], ['D', 'Prestataire, applications essentielles', 0.5, "Les postes de travail ne sont pas surveillés."], ['E', None, None, None]]
    for i, (k, n, q, t) in enumerate(op, start=L + 1):
        exemple(sy, i, [None, n, None, None, None, None, q, None, None, None, None, None, None, t]); sy[f'A{i}'] = k; r = i
        c = lambda col, cond='': f"SUMIFS(Coûts!${col}${L+1}:${col}${F},Coûts!$A${L+1}:$A${F},$A{r}{cond})"
        te = f',Coûts!$C${L+1}:$C${F},"Temps (jours)"'
        sy[f'C{r}'] = f'=IF(B{r}="","",' + c('G', f',Coûts!$C${L+1}:$C${F},"Argent"') + ')'
        sy[f'D{r}'] = f'=IF(B{r}="","",' + '+'.join(c(x, te) for x in 'DEF') + ')'
        sy[f'E{r}'] = f'=IF(B{r}="","",' + c('G') + ')'; sy[f'F{r}'] = f'=IF(B{r}="","",E{r}/3)'
        for x, h in zip('HIJ', (1, 2, 3)): sy[f'{x}{r}'] = f'=IF(OR(B{r}="",G{r}="",Hypothèses!$D${L+h}=""),"",G{r}*Hypothèses!$D${L+h})'
        sy[f'K{r}'] = f'=IF(OR(B{r}="",I{r}="",F{r}=0),"",(I{r}-F{r})/F{r})'
        sy[f'L{r}'] = f'=IF(OR(B{r}="",G{r}="",G{r}=0,F{r}=0),"",Hypothèses!$B${L+2}*G{r}/F{r})'
        sy[f'M{r}'] = f'=IF(OR(B{r}="",J{r}=""),"",IF(F{r}=0,"Aucun coût saisi",IF(H{r}>=F{r},"Rentable dans les trois hypothèses",IF(I{r}>=F{r},"Rentable dès l\'hypothèse centrale",IF(J{r}>=F{r},"Rentable dans la seule hypothèse défavorable","Non rentable par ce seul calcul")))))'
        for x in 'CEFHIJ': sy[f'{x}{r}'].number_format = '# ##0 "€"'
        sy[f'G{r}'].number_format = '0%'; sy[f'K{r}'].number_format = '+0%;-0%;0%'; sy[f'L{r}'].number_format = '0.0'
    cadre(sy, L + 1, L + 5)
    for r in range(L + 1, L + 4): hy[f'B{r}'].number_format = hy[f'D{r}'].number_format = '# ##0 "€"'
    hy[f'B{J}'].number_format = '# ##0 "€"'
    for r in range(L + 1, F + 1): co[f'G{r}'].number_format = '# ##0 "€"'
    for v, k in (('Option ou nature manquante', 'FFD6C8'), ('Année à compléter', 'FBEBC2'), ('Source manquante', 'FBEBC2'), ('Complet', 'D7F5E3')): co.conditional_formatting.add(f'I{L+1}:I{F}', CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=k)))
    mode_emploi(wb, ref, ["Nommez d'abord vos options dans l'onglet Comparaison. Gardez l'option A : ne rien changer.",
        "Dans l'onglet Coûts, une ligne par poste. Pour le temps, saisissez des jours : le tableur les convertit en euros.",
        "Dans l'onglet Hypothèses, remplissez les trois scénarios avec la finance et les métiers, puis notez d'où viennent les chiffres.",
        "La part de la perte évitée est une estimation. Si vous l'ignorez, essayez plusieurs valeurs et regardez si la conclusion change.",
        "L'équilibre indique la fréquence à partir de laquelle l'option se paie, avec le coût d'incident de l'hypothèse centrale.",
        "Un résultat négatif se montre. Une obligation, un événement rare ou un contrat possible peuvent justifier la dépense : écrivez-le dans la dernière colonne.",
        "N'additionnez pas les pertes évitées par deux projets qui réduisent le même risque.", "Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-14_calculateur-business-case.xlsx')

def analyse_des_ecarts():
    from datetime import datetime
    ref = 'NP-REG-15'; wb = Workbook(); L, F, G = 5, 125, 20
    def t(w, plage, cs):
        for v, c in cs: w.conditional_formatting.add(plage, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=c)))
    sy = wb.active; sy.title = 'Synthèse'; bandeau(sy, 'Écarts et maturité', ref, 0)
    entetes(sy, L, [('Résultat', 46), ('Nombre', 12), ('À savoir', 60)])
    ec = wb.create_sheet('Écarts'); bandeau(ec, 'Analyse des écarts', ref, 0)
    entetes(ec, L, [('Référence', 13), ('Exigence, en une phrase', 44), ('Statut', 13), ('Ce que montre la preuve, date', 40), ('Ce qui manque, ou justification', 40), ('Risque', 11), ('Travail (jours)', 10), ('Priorité', 20), ('Décision', 16), ('Responsable (fonction)', 24), ('Échéance', 13), ('Constat', 26)])
    ma = wb.create_sheet('Maturité'); bandeau(ma, 'Maturité par domaine', ref, 0)
    Q = ['Fait régulièrement ?', 'Responsable et suivi ?', 'Pareil partout, règle connue ?', 'Un remplaçant y arrive ?', 'Mesuré, avec réaction ?', 'Amélioré cette année ?']
    entetes(ma, L, [('Domaine', 32)] + [(q, 13) for q in Q] + [('Niveau constaté', 12), ('Cible', 9), ('Écart', 9), ('Preuve, ou lieu qui fixe le niveau', 50), ('Constat', 26)])
    d = lambda j, m: datetime(2027, m, j)
    ex = [
        ['A.8.13', 'Sauvegarder et tester la restauration', 'Partiel', '3 applications sur 5, test du 3 octobre', 'Deux applications sans copie isolée', 'Élevé', 12, None, 'Corriger', 'DSI', d(31, 3)],
        ['A.5.18', "Retirer les accès au départ d'une personne", 'Partiel', 'Extrait des comptes', 'Comptes fermés avec retard', 'Élevé', 3, None, 'Corriger', 'DSI', d(29, 1)],
        ['A.8.15', 'Conserver les journaux', 'Partiel', 'Réglage constaté : sept jours', 'Durée trop courte pour enquêter', 'Moyen', 10, None, 'Reporter', 'RSSI', d(31, 12)],
        ['A.5.9', 'Tenir un inventaire', 'Partiel', 'Inventaire des matériels', 'Les logiciels manquent', 'Moyen', 4, None, 'Corriger', 'DSI', d(30, 4)],
        ['A.7.2', "Contrôler l'entrée des visiteurs", 'Partiel', 'Registre à l\'accueil', 'La règle n\'est pas écrite', 'Faible', 1, None, 'Corriger', 'Services généraux', d(30, 6)],
        ['A.8.5', 'Authentifier de façon sûre', 'En place', '45 comptes sur 45', None, None, None, None, None, None, None],
        ['A.8.28', 'Coder de façon sûre', 'Sans objet', None, 'Aucun développement, confirmé par la DSI', None, None, None, None, None, None]]
    for i, v in enumerate(ex, start=L + 1): exemple(ec, i, v)
    mx = [['Reprise', 'Oui', 'Oui', 'Oui', 'Oui', 'Non', 'Non', None, 4, None, 'Tests trimestriels'], ['Accès à distance', 'Oui', 'Oui', 'Oui', 'Oui', 'Non', 'Non', None, 3, None, 'Relevé mensuel'], ['Correctifs', 'Oui', 'Oui', 'Non', 'Oui', 'Oui', 'Non', None, 3, None, "Les équipements industriels échappent à la règle"],
          ['Fournisseurs', 'Oui', 'Oui', 'Oui', 'Non', 'Non', 'Non', None, 3, None, 'Tout repose sur une personne'], ['Sensibilisation', 'Oui', 'Oui', 'Non', 'Oui', 'Non', 'Non', None, 3, None, "Pratiques différentes à l'entrepôt"], ['Détection', 'Non', 'Oui', 'Non', 'Non', 'Non', 'Non', None, 2, None, 'Surveillance démarrée récemment']]
    for i, v in enumerate(mx, start=L + 1): exemple(ma, i, v)
    for r in range(L + 1, F + 1):
        ec[f'H{r}'] = f'=IF(OR(C{r}="",C{r}="En place",C{r}="Sans objet"),"",IF(OR(F{r}="",G{r}=""),"À estimer",IF(F{r}="Élevé",IF(G{r}<=5,"1. Tout de suite","2. À planifier"),IF(F{r}="Moyen",IF(G{r}<=5,"2. À planifier","3. Ensuite"),IF(G{r}<=5,"3. Ensuite","4. Accepter ?")))))'
        ec[f'L{r}'] = f'=IF(B{r}="","",IF(C{r}="","Statut à donner",IF(C{r}="En place",IF(D{r}="","Preuve manquante","Complet"),IF(E{r}="",IF(C{r}="Sans objet","Justification manquante","Écart à décrire"),IF(C{r}="Sans objet","Complet",IF(I{r}="","Décision à prendre",IF(J{r}="","Responsable manquant",IF(K{r}="","Échéance manquante","Complet"))))))))'
        ec[f'K{r}'].number_format = 'dd/mm/yyyy'
    for r in range(L + 1, G + 1):
        # Le niveau s'arrête à la première réponse négative.
        ma[f'H{r}'] = f'=IF(OR(A{r}="",COUNTA(B{r}:G{r})<6),"",IF(OR(B{r}="Non",C{r}="Non"),1,IF(OR(D{r}="Non",E{r}="Non"),2,IF(F{r}="Non",3,IF(G{r}="Non",4,5)))))'
        ma[f'J{r}'] = f'=IF(OR(H{r}="",I{r}=""),"",MAX(0,I{r}-H{r}))'
        ma[f'L{r}'] = f'=IF(A{r}="","",IF(H{r}="","Questions à compléter",IF(K{r}="","Preuve manquante",IF(I{r}="","Cible à fixer",IF(I{r}-H{r}>1,"Cible lointaine : par étapes",IF(J{r}=0,"Cible atteinte","À faire progresser"))))))'
    c = lambda k, v: f"COUNTIF(Écarts!${k}${L+1}:${k}${F},\"{v}\")"
    lignes = [('Exigences examinées', f'=COUNTA(Écarts!$C${L+1}:$C${F})', 'Lignes qui ont reçu un statut.')] + [(n, '=' + c('C', n), x) for n, x in (('En place', 'Constaté, avec une preuve.'), ('Partiel', "Une partie du périmètre ou de l'année manque."), ('Absent', "Rien, ou seulement une intention."), ('Sans objet', 'Relisez les justifications une fois par an.'))] + [
        ('Écarts à risque élevé encore ouverts', f'=COUNTIFS(Écarts!$F${L+1}:$F${F},"Élevé",Écarts!$C${L+1}:$C${F},"Partiel")+COUNTIFS(Écarts!$F${L+1}:$F${F},"Élevé",Écarts!$C${L+1}:$C${F},"Absent")', 'Le premier chiffre à donner à la direction.'),
        ('Jours nécessaires pour les écarts à corriger', f'=SUMIFS(Écarts!$G${L+1}:$G${F},Écarts!$I${L+1}:$I${F},"Corriger")', 'À comparer avec les jours disponibles.'),
        ('Jours disponibles cette année', 28, 'À remplacer par les vôtres.'), ('Marge', f'=B{L+8}-B{L+7}', "Une marge négative impose un choix : moins d'écarts, ou davantage de moyens."),
        ('Domaines sous leur cible de maturité', f'=COUNTIF(Maturité!$J${L+1}:$J${G},">0")', "Aucune moyenne n'est calculée : regardez les domaines un par un."), ('Lignes incomplètes', f'=COUNTIF(Écarts!$L${L+1}:$L${F},"*manquant*")+COUNTIF(Écarts!$L${L+1}:$L${F},"*à donner")+COUNTIF(Écarts!$L${L+1}:$L${F},"*à décrire")+COUNTIF(Écarts!$L${L+1}:$L${F},"*à prendre")', 'À terminer avant de présenter le résultat.')]
    for i, v in enumerate(lignes, start=L + 1):
        for k, x in zip('ABC', v): sy[f'{k}{i}'] = x
    cadre(sy, L + 1, L + len(lignes)); cadre(ec, L + 1, F); cadre(ma, L + 1, G); sy.freeze_panes = None
    liste(ec, ['En place', 'Partiel', 'Absent', 'Sans objet'], f'C{L+1}:C{F}'); liste(ec, ['Élevé', 'Moyen', 'Faible'], f'F{L+1}:F{F}'); liste(ec, ['Corriger', 'Reporter', 'Accepter'], f'I{L+1}:I{F}'); liste(ma, ['Oui', 'Non'], f'B{L+1}:G{G}'); liste(ma, list('12345'), f'I{L+1}:I{G}')
    t(ec, f'C{L+1}:C{F}', (('En place', 'D7F5E3'), ('Partiel', 'FBEBC2'), ('Absent', 'FFD6C8'))); t(ec, f'H{L+1}:H{F}', (('1. Tout de suite', 'FFD6C8'), ('2. À planifier', 'FBEBC2')))
    t(ec, f'L{L+1}:L{F}', (('Complet', 'D7F5E3'),)); t(ma, f'L{L+1}:L{G}', (('Cible atteinte', 'D7F5E3'), ('À faire progresser', 'FBEBC2'), ('Cible lointaine : par étapes', 'FFD6C8'), ('Preuve manquante', 'FFD6C8')))
    mode_emploi(wb, ref, ["Écrivez d'abord la cible, le périmètre et le niveau de preuve attendu.",
        "Une ligne par exigence, reformulée avec vos mots. Le texte des normes ISO est protégé : achetez-le et ne le recopiez pas ici.",
        "« En place » demande une preuve datée. « Sans objet » demande une justification.",
        "La priorité combine le risque et le travail. Une obligation avec une date peut passer devant : la décision vous appartient.",
        "Dans l'onglet Maturité, répondez par oui ou par non. Le niveau s'arrête au premier non.",
        "Si deux sites répondent différemment, notez le plus faible et écrivez lequel, ou créez une ligne par site.",
        "Dans la Synthèse, remplacez les 28 jours par le temps dont vous disposez.", "Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-15_analyse-des-ecarts.xlsx')

def registre_des_incidents():
    from datetime import datetime as D
    ref = 'NP-REG-16'; wb = Workbook(); L, F, G = 5, 105, 25; H = 'dd/mm/yyyy hh:mm'
    def t(w, plage, cs):
        for v, c in cs: w.conditional_formatting.add(plage, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=c)))
    rg = wb.active; rg.title = 'Incidents'; bandeau(rg, 'Registre des incidents', ref, 0)
    entetes(rg, L, [('N°', 8), ('Ce qui s\'est passé', 42), ('Niveau', 11), ('Début estimé', 17), ('Détecté le', 17), ('Contenu le', 17), ('Service rétabli le', 17), ('Détecté par', 18), ('Heures pour détecter', 11), ('Heures pour contenir', 11), ('Heures pour rétablir', 11), ('Coût constaté', 12), ('Cause', 36), ('Ce que nous changeons', 40), ('Responsable (fonction)', 22), ('Constat', 26)])
    ec = wb.create_sheet('Échéances'); bandeau(ec, 'Signalements et échéances', ref, 0)
    entetes(ec, L, [('N°', 8), ('Vers qui', 34), ('Quoi', 30), ('Point de départ', 17), ('Délai (heures)', 11), ('À faire avant le', 17), ('Fait le', 17), ('Par (fonction)', 22), ('État', 20), ('Référence ou accusé de réception', 34)])
    mc = wb.create_sheet('Main courante'); bandeau(mc, 'Main courante', ref, 0)
    entetes(mc, L, [('N°', 8), ('Date et heure', 17), ('Fait constaté, ou décision prise', 62), ('Nature', 14), ('Ce que l\'on savait à ce moment', 48), ('Décidé ou rapporté par (fonction)', 30), ('Noté par', 20)])
    sy = wb.create_sheet('Synthèse'); bandeau(sy, 'Synthèse de la période', ref, 0); entetes(sy, L, [('Résultat', 46), ('Valeur', 14), ('À savoir', 60)])
    ex = [['I-01', 'Messages envoyés au mauvais client', 'Mineur', D(2027, 1, 19, 9, 0), D(2027, 1, 19, 11, 0), D(2027, 1, 19, 11, 30), D(2027, 1, 19, 11, 30), 'Salarié', None, None, None, 0, 'Deux clients au nom presque identique', 'Afficher la ville à côté du nom', 'Directrice commerciale'],
          ['I-02', 'Rançongiciel sur deux serveurs, dont la planification', 'Majeur', D(2027, 2, 10, 17, 0), D(2027, 2, 11, 5, 40), D(2027, 2, 11, 5, 52), D(2027, 2, 12, 4, 0), 'Prestataire', None, None, None, 29000, 'Pièce jointe ouverte ; signalement non lu après 17 heures', 'Signalements hors horaires vers la surveillance', 'RSSI']]
    for i, v in enumerate(ex, start=L + 1): exemple(rg, i, v)
    dep = D(2027, 2, 11, 6, 25)
    for i, v in enumerate([['I-02', 'Client agroalimentaire', 'Alerte prévue au contrat', dep, 4, None, D(2027, 2, 11, 10, 50), 'Directrice commerciale'], ['I-02', 'Autorité compétente (NIS2)', 'Alerte précoce', dep, 24, None, D(2027, 2, 11, 17, 20), 'RSSI'], ['I-02', 'Autorité compétente (NIS2)', 'Notification', dep, 72, None, D(2027, 2, 13, 11, 0), 'RSSI'], ['I-02', 'Gendarmerie', 'Plainte', dep, 72, None, D(2027, 2, 12, 14, 30), 'Directeur général'], ['I-02', 'Autorité compétente (NIS2)', 'Rapport final, un mois après la notification', D(2027, 2, 13, 11, 0), 672, None, None, 'RSSI']], start=L + 1): exemple(ec, i, v)
    for i, v in enumerate([['I-02', D(2027, 2, 11, 5, 40), 'Fichiers renommés sur deux serveurs', 'Fait', 'Étendue inconnue', 'Prestataire de surveillance', 'Astreinte'], ['I-02', D(2027, 2, 11, 5, 52), 'Isolement des deux serveurs, sans extinction', 'Décision', 'Attaque en cours', 'Technicien d\'astreinte', 'Astreinte'], ['I-02', D(2027, 2, 11, 6, 40), 'Coupure préventive de trois applications', 'Décision', 'Aucun signe sur ces applications, étendue inconnue', 'Directeur des opérations', 'Secrétaire']], start=L + 1): exemple(mc, i, v)
    for r in range(L + 1, F + 1):
        for k, a, b in (('I', 'D', 'E'), ('J', 'E', 'F'), ('K', 'E', 'G')):
            rg[f'{k}{r}'] = f'=IF(OR({a}{r}="",{b}{r}=""),"",ROUND(({b}{r}-{a}{r})*24,1))'; rg[f'{k}{r}'].number_format = '0.0'
        rg[f'P{r}'] = f'=IF(B{r}="","",IF(C{r}="","Niveau à donner",IF(OR(AND(D{r}<>"",E{r}<>"",D{r}>E{r}),AND(E{r}<>"",F{r}<>"",E{r}>F{r}),AND(F{r}<>"",G{r}<>"",F{r}>G{r})),"Ordre des dates à vérifier",IF(F{r}="","En cours",IF(G{r}="","Contenu, à rétablir",IF(M{r}="","Cause à trouver",IF(N{r}="","Action à décider",IF(O{r}="","Responsable manquant","Complet"))))))))'
        for k in 'DEFG': rg[f'{k}{r}'].number_format = H
        rg[f'L{r}'].number_format = '# ##0 "€"'; mc[f'B{r}'].number_format = H
        ec[f'F{r}'] = f'=IF(OR(D{r}="",E{r}=""),"",D{r}+E{r}/24)'
        ec[f'I{r}'] = f'=IF(F{r}="","",IF(G{r}="",IF(NOW()>F{r},"Dépassée","À faire"),IF(ROUND((G{r}-F{r})*1440,0)<=0,"Faite à temps","Faite en retard")))'
        for k in 'DFG': ec[f'{k}{r}'].number_format = H
    def nb(n): return f'=COUNTIF(Incidents!$C${L+1}:$C${F},"{n}")'
    def med(k): return f'=IF(COUNT(Incidents!${k}${L+1}:${k}${F})=0,"",MEDIAN(Incidents!${k}${L+1}:${k}${F}))'
    def mx(k): return f'=IF(COUNT(Incidents!${k}${L+1}:${k}${F})=0,"",MAX(Incidents!${k}${L+1}:${k}${F}))'
    li = [('Incidents mineurs', nb('Mineur'), "Une hausse peut signifier que l'on signale mieux."), ('Incidents sérieux', nb('Sérieux'), ''), ('Incidents majeurs', nb('Majeur'), 'Chacun donne lieu à un retour d\'expérience.'),
          ('Heures pour détecter, médiane', med('I'), 'Du début estimé à la détection.'), ('Heures pour détecter, maximum', mx('I'), 'Le cas à étudier en premier.'), ('Heures pour contenir, médiane', med('J'), 'De la détection à l\'arrêt de la propagation.'), ('Heures pour rétablir, maximum', mx('K'), 'À comparer avec la durée d\'arrêt acceptée.'),
          ('Coût constaté sur la période', f'=SUM(Incidents!$L${L+1}:$L${F})', 'À reprendre dans le registre des risques.'), ('Signalements en retard ou dépassés', f'=COUNTIF(Échéances!$I${L+1}:$I${F},"Faite en retard")+COUNTIF(Échéances!$I${L+1}:$I${F},"Dépassée")', 'Vérifiez qui en est chargé, et son remplaçant.')]
    for i, v in enumerate(li, start=L + 1):
        for k, x in zip('ABC', v): sy[f'{k}{i}'] = x
    sy[f'B{L+8}'].number_format = '# ##0 "€"'; sy.freeze_panes = None
    cadre(rg, L + 1, F); cadre(ec, L + 1, F); cadre(mc, L + 1, F); cadre(sy, L + 1, L + len(li))
    liste(rg, ['Mineur', 'Sérieux', 'Majeur'], f'C{L+1}:C{F}'); liste(rg, ['Salarié', 'Informatique', 'Prestataire', 'Client', 'Autorité', 'Attaquant'], f'H{L+1}:H{F}'); liste(mc, ['Fait', 'Décision', 'Message'], f'D{L+1}:D{F}')
    t(rg, f'C{L+1}:C{F}', (('Majeur', 'FFD6C8'), ('Sérieux', 'FBEBC2'), ('Mineur', 'CFF3F3'))); t(rg, f'P{L+1}:P{F}', (('Complet', 'D7F5E3'), ('En cours', 'FFD6C8'), ('Ordre des dates à vérifier', 'FFD6C8'), ('Contenu, à rétablir', 'FBEBC2')))
    t(ec, f'I{L+1}:I{F}', (('Dépassée', 'FFD6C8'), ('Faite en retard', 'FBEBC2'), ('À faire', 'CFF3F3'), ('Faite à temps', 'D7F5E3')))
    mode_emploi(wb, ref, ["Imprimez quelques pages vides de la main courante : le jour venu, ce fichier peut être inaccessible.",
        "Dates et heures s'écrivent ainsi : 11/02/2027 05:40.",
        "Dans l'onglet Échéances, notez l'heure à laquelle vous avez compris l'importance de l'incident. Les délais courent week-end compris.",
        "Les délais des exemples sont à vérifier avec vos contrats et les textes en vigueur. Pour le rapport final, 672 heures représentent quatre semaines : une marge sous le mois prévu par NIS2.",
        "La main courante ne se corrige pas après coup. Ajoutez une ligne si un fait se révèle faux.",
        "Le début estimé vient de l'enquête. Laissez la case vide tant que vous l'ignorez.",
        "Limitez l'accès à ce fichier : il décrit vos faiblesses. Écrivez des fonctions, sans nommer les personnes.", "Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-16_registre-des-incidents.xlsx')

def analyse_dimpact():
    from datetime import date as J
    ref = 'NP-REG-17'; wb = Workbook(); L, F = 5, 65
    def t(w, plage, cs):
        for v, c in cs: w.conditional_formatting.add(plage, CellIsRule(operator='equal', formula=[f'"{v}"'], fill=PatternFill('solid', fgColor=c)))
    a = wb.active; a.title = 'Activités'; bandeau(a, "Analyse d'impact sur l'activité", ref, 0)
    entetes(a, L, [('Activité', 34), ('Responsable (fonction)', 26), ('Après 4 h', 9), ('Après 1 jour', 9), ('Après 3 jours', 9), ('Après 1 semaine', 10), ('Dommage principal', 32), ('Limite (heures)', 11), ('Reprise visée, RTO (heures)', 13), ('Données perdues au plus, RPO (heures)', 15), ('Niveau minimal pour reprendre', 38), ('Période critique', 28), ('Rang', 8), ('Constat', 27)])
    d = wb.create_sheet('Dépendances'); bandeau(d, 'Dépendances et secours', ref, 0)
    entetes(d, L, [('Activité', 34), ('Ressource nécessaire', 36), ('Type', 15), ('Secours prévu', 38), ('Partage-t-il quelque chose avec le principal ?', 18), ('Lequel ?', 30), ('Objectif (heures)', 11), ('Constaté au dernier essai (heures)', 14), ('État', 24)])
    e = wb.create_sheet('Essais'); bandeau(e, 'Essais de continuité', ref, 0)
    entetes(e, L, [('Date', 13), ('Activité', 34), ("Type d'essai", 22), ('Reprise visée (heures)', 12), ('Reprise constatée (heures)', 13), ('Perte visée (heures)', 12), ('Perte constatée (heures)', 13), ('Par le remplaçant seul', 13), ('Résultat', 24), ('Action décidée', 44)])
    sy = wb.create_sheet('Synthèse'); bandeau(sy, 'Synthèse pour la direction', ref, 0); entetes(sy, L, [('Résultat', 52), ('Valeur', 14), ('À savoir', 60)])
    for i, v in enumerate([['Suivi des températures', 'Chef de quai', 4, 4, 4, 4, 'Marchandise perdue, risque sanitaire', 2, .5, .25, 'Relevé à la main toutes les trente minutes', 'Été'],
        ['Expéditions', 'Directeur des opérations', 2, 4, 4, 4, 'Pénalités, puis perte de clients', 24, 16, 4, '25 camions sur 40, produits frais d\'abord', 'Novembre et décembre'],
        ['Paie', 'Directrice des ressources humaines', 1, 1, 4, 4, 'Salariés sans revenu', 72, 48, 24, 'Reprendre les montants du mois précédent', 'Du 25 au 30 du mois'],
        ['Facturation', 'Directrice financière', 1, 1, 2, 4, 'Trésorerie', 120, 72, 24, 'Facturer les dix plus gros clients', 'Fin de mois'],
        ['Site internet', 'Directrice commerciale', 1, 1, 2, 3, 'Gêne pour les visiteurs', 240, 168, 168, None, None]], start=L + 1): exemple(a, i, v)
    for i, v in enumerate([['Suivi des températures', 'Sondes et réseau du quai', 'Informatique', 'Thermomètres à main', 'Non', None, None, .3], ['Expéditions', 'Logiciel de planification', 'Informatique', 'Restauration dans le nuage', 'Non', None, None, 15],
        ['Expéditions', 'Liaison internet', 'Fournisseur', 'Second opérateur', 'Oui', 'Même tranchée devant le site', None, None], ['Expéditions', 'Planificateur des tournées', 'Personnes', 'Deux collègues formés', 'Non', None, None, None], ['Paie', 'Prestataire de paie', 'Fournisseur', None, None, None, None, None]], start=L + 1): exemple(d, i, v)
    exemple(e, L + 1, [J(2027, 1, 23), 'Expéditions', 'Essai en parallèle', None, 15, None, 3.7, 'Non', None, 'Compléter la procédure ; le remplaçant refait l\'essai en avril'])
    A = f'Activités!$A${L+1}:$A${F}'
    def cherche(c, col): return f'IFERROR(IF(INDEX(Activités!${col}${L+1}:${col}${F},MATCH({c},{A},0))="","",INDEX(Activités!${col}${L+1}:${col}${F},MATCH({c},{A},0))),"")'
    for r in range(L + 1, F + 1):
        a[f'M{r}'] = f'=IF(H{r}="","",RANK(H{r},$H${L+1}:$H${F},1))'
        a[f'N{r}'] = f'=IF(A{r}="","",IF(H{r}="","Limite à fixer",IF(H{r}>IF(C{r}=4,4,IF(D{r}=4,24,IF(E{r}=4,72,IF(F{r}=4,168,99999)))),"Limite trop longue",IF(I{r}="","Reprise à fixer",IF(I{r}>=H{r},"Reprise trop lente",IF(J{r}="","Perte à fixer",IF(K{r}="","Niveau minimal à décrire","Cohérent")))))))'
        d[f'G{r}'] = f'=IF(A{r}="","",{cherche(f"A{r}", "I")})'
        d[f'I{r}'] = f'=IF(B{r}="","",IF(D{r}="","Sans secours",IF(E{r}="Oui","Secours commun",IF(E{r}<>"Non","Partage à vérifier",IF(H{r}="","Jamais essayé",IF(G{r}="","Objectif manquant",IF(H{r}>G{r},"Trop lent","Couvert")))))))'
        e[f'D{r}'] = f'=IF(B{r}="","",{cherche(f"B{r}", "I")})'; e[f'F{r}'] = f'=IF(B{r}="","",{cherche(f"B{r}", "J")})'; e[f'A{r}'].number_format = 'dd/mm/yyyy'
        e[f'I{r}'] = f'=IF(OR(B{r}="",A{r}=""),"",IF(OR(D{r}="",F{r}=""),"Objectif manquant",IF(OR(E{r}="",G{r}=""),"Mesure manquante",IF(OR(E{r}>D{r},G{r}>F{r}),"Objectif manqué",IF(H{r}="Oui","Réussi","Réussi, avec de l\'aide")))))'
    def n(f, c, v): return f'=COUNTIF({f}!${c}${L+1}:${c}${F},"{v}")'
    li = [("Activités analysées", f'=COUNTA({A})', "Toutes les directions ont-elles été entendues ?"), ("Activités à reprendre en 24 heures ou moins", n('Activités', 'H', '<=24'), "Une fiche de continuité pour chacune."), ("Activités dont les durées sont cohérentes", n('Activités', 'N', 'Cohérent'), "Les autres sont signalées dans la colonne Constat."),
          ("Ressources sans secours", n('Dépendances', 'I', 'Sans secours'), "À traiter, ou à accepter par écrit."), ("Secours qui partagent quelque chose avec le principal", n('Dépendances', 'I', 'Secours commun'), "Ils peuvent tomber en même temps."), ("Secours jamais essayés", n('Dépendances', 'I', 'Jamais essayé'), "Le programme d'essais commence ici."),
          ("Essais qui ont atteint leur objectif", n('Essais', 'I', 'Réussi*'), "Avec ou sans aide."), ("Dernier essai", f'=IF(COUNT(Essais!$A${L+1}:$A${F})=0,"Aucun",MAX(Essais!$A${L+1}:$A${F}))', "Plus d'un an ? Fixez une date.")]
    for i, v in enumerate(li, start=L + 1):
        for k, x in zip('ABC', v): sy[f'{k}{i}'] = x
    sy[f'B{L+8}'].number_format = 'dd/mm/yyyy'; sy.freeze_panes = None
    for w in (a, d, e): cadre(w, L + 1, F)
    cadre(sy, L + 1, L + len(li))
    liste(a, ['1', '2', '3', '4'], f'C{L+1}:F{F}'); liste(d, ['Personnes', 'Lieu', 'Informatique', 'Fournisseur', 'Énergie', 'Informations'], f'C{L+1}:C{F}'); liste(d, ['Oui', 'Non', 'À vérifier'], f'E{L+1}:E{F}')
    liste(e, ['Relecture', 'Parcours du plan', 'Simulation', 'Essai en parallèle', 'Bascule complète'], f'C{L+1}:C{F}'); liste(e, ['Oui', 'Non'], f'H{L+1}:H{F}')
    for v, c in ((4, 'FFD6C8'), (3, 'FBEBC2'), (2, 'CFF3F3')): a.conditional_formatting.add(f'C{L+1}:F{F}', CellIsRule(operator='equal', formula=[str(v)], fill=PatternFill('solid', fgColor=c)))
    t(a, f'N{L+1}:N{F}', (('Cohérent', 'D7F5E3'), ('Limite trop longue', 'FFD6C8'), ('Reprise trop lente', 'FFD6C8'), ('Niveau minimal à décrire', 'FBEBC2'), ('Limite à fixer', 'FBEBC2'), ('Reprise à fixer', 'FBEBC2'), ('Perte à fixer', 'FBEBC2')))
    t(d, f'I{L+1}:I{F}', (('Couvert', 'D7F5E3'), ('Sans secours', 'FFD6C8'), ('Secours commun', 'FFD6C8'), ('Trop lent', 'FFD6C8'), ('Jamais essayé', 'FBEBC2'), ('Partage à vérifier', 'FBEBC2')))
    t(e, f'I{L+1}:I{F}', (('Réussi', 'D7F5E3'), ("Réussi, avec de l'aide", 'CFF3F3'), ('Objectif manqué', 'FFD6C8'), ('Mesure manquante', 'FBEBC2')))
    mode_emploi(wb, ref, ["Interrogez chaque responsable d'activité pendant une heure. Parlez de son travail, sans citer de logiciel.",
        "Notez le dommage après chaque durée : 1 négligeable, 2 gênant, 3 grave, 4 inacceptable.",
        "La limite est l'heure à partir de laquelle le dommage devient inacceptable. Retenez le pire moment plausible.",
        "La reprise visée reste sous la limite, avec une marge. Le fichier le vérifie.",
        "Dans l'onglet Dépendances, reprenez exactement le nom de l'activité pour retrouver son objectif.",
        "Un secours commun partage un bâtiment, un câble, un prestataire ou un compte avec le système principal.",
        "Faites approuver l'ordre final par la direction, et relisez l'ensemble chaque année.", "Les lignes en italique sont des exemples, à supprimer."])
    enregistrer(wb, 'NP-REG-17_analyse-dimpact.xlsx')

if __name__ == '__main__':
    registre_des_risques(); registre_des_derogations(); grille_de_revue(); autodiagnostic(); matrice_raci(); besoins_de_securite(); feuille_de_route(); inventaire_des_actifs(); registre_des_exigences(); registre_des_mesures(); calendrier_du_programme(); registre_des_changements(); plan_de_sensibilisation(); registre_des_fournisseurs(); tableau_de_bord(); calculateur(); analyse_des_ecarts(); registre_des_incidents(); analyse_dimpact()
