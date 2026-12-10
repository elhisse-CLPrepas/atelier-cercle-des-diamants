from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '00_PILOTAGE/Rapport-Association-Livre-Perspectives-Marrakech-2026-12-10.docx'
doc = Document()
s = doc.sections[0]
s.page_width, s.page_height = Inches(8.5), Inches(11)
s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Inches(1)
for name in ['Normal', 'Title', 'Subtitle', 'Heading 1', 'Heading 2', 'Header', 'Footer']:
    st = doc.styles[name]
    st.font.name = 'Times New Roman'
    st.font.color.rgb = __import__('docx').shared.RGBColor(0, 0, 0)
    rf = st.element.get_or_add_rPr().get_or_add_rFonts()
    for a in ['asciiTheme', 'hAnsiTheme', 'eastAsiaTheme', 'cstheme']:
        rf.attrib.pop(qn('w:' + a), None)
    rf.set(qn('w:ascii'), 'Times New Roman')
    rf.set(qn('w:hAnsi'), 'Times New Roman')
normal = doc.styles['Normal']
normal.font.size = Pt(12)
normal.paragraph_format.line_spacing = 1.1
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.widow_control = True
doc.styles['Title'].font.size = Pt(19)
for b in doc.styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'):
    b.set(qn('w:val'), 'nil')
for n, size in [('Heading 1', 15), ('Heading 2', 13)]:
    st = doc.styles[n]
    st.font.size = Pt(size)
    st.paragraph_format.space_before = Pt(12)
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.keep_with_next = True
doc.styles['Header'].font.size = Pt(9)
doc.styles['Footer'].font.size = Pt(9)
s.header.paragraphs[0].text = 'LE CERCLE DES DIAMANTS — RAPPORT DE SYNTHÈSE'
foot = s.footer.paragraphs[0]
foot.text = '10 décembre 2026 — Version pour relecture'
foot.add_run('\t')
field = OxmlElement('w:fldSimple')
field.set(qn('w:instr'), 'PAGE')
foot._p.append(field)

def p(t):
    doc.add_paragraph(t)

def h(t):
    doc.add_heading(t, 2)

def page(t):
    doc.add_page_break()
    doc.add_heading(t, 1)

doc.add_heading('Le Cercle des Diamants', 0)
doc.add_paragraph('Association, projet de livre et perspectives à Marrakech', style='Subtitle')
p('Rapport préparé pour Abderrahman EL HISSE\nAtelier LN-IA — 10 décembre 2026')
doc.add_heading('Objet du rapport', 1)
p('Ce rapport propose de relier la préparation du livre sur le Cercle des Diamants à une démarche locale à Marrakech : documenter les expériences, recueillir des paroles et organiser une première rencontre de travail. Le livre pourrait devenir un support de mémoire et de dialogue, à condition de s’appuyer sur des sources précises et sur les contributions effectivement recueillies.')
p('Le dossier permet déjà de présenter les origines et les orientations annoncées par l’association. Il contient une introduction et un chapitre pilote. La prochaine étape consiste à consolider ce premier texte, puis à l’enrichir avec des archives et des entretiens. La présente note expose des perspectives ; elle ne constate aucun nouveau programme local ni engagement de partenaire.')
h('Une démarche en trois volets')
p('Le premier volet présente l’identité et les formes d’activité du Cercle. Le deuxième précise l’ambition du livre et son état de préparation. Le troisième propose une démarche progressive à Marrakech, avec des résultats concrets à produire avant d’envisager un développement plus large.')
h('Périmètre documentaire')
p('Les faits sur l’association sont attribués à sa présentation institutionnelle S001. Les indications sur le livre proviennent du dossier de travail de l’auteur. Les perspectives à Marrakech sont des propositions éditoriales et opérationnelles, sans budget arrêté ni calendrier engagé. Les références et les limites figurent à la fin du rapport.')
p('Le projet de livre est porté par Abderrahman EL HISSE dans l’Atelier LN-IA. Aucun statut de livre officiel de l’association ni partenariat éditorial ou financier n’est établi dans les pièces du dossier.')

page('1. L’association et ses orientations')
h('Une initiative citoyenne, puis une association')
p('Le Cercle des Diamants se présente comme une association à but non lucratif, à vocation humaniste et éducative. La brochure situe la naissance de l’initiative citoyenne en mars 2020 et date la création de l’association du 20 janvier 2021. Ces deux jalons doivent rester distincts : le premier concerne l’origine du collectif ; le second correspond à la création associative telle qu’elle est rapportée dans ce document. [S001, p. 3 et 8]')
h('Le partage du savoir et l’accompagnement')
p('Le document décrit un collectif d’experts de plusieurs disciplines, réunis autour du développement personnel et professionnel. Il annonce deux axes : le partage du savoir ; l’éducation, la formation et le mentorat. Les publics mentionnés comprennent des adultes et des jeunes, des personnes actives, des entrepreneurs, des étudiants et des acteurs associatifs. [S001, p. 3]')
p('Les valeurs énoncées sont le partage, l’esprit d’équipe, l’agilité, la bienveillance, l’engagement et l’excellence. Pour le livre, leur intérêt sera de les relier à des choix observables : préparation d’une rencontre, répartition des responsabilités, accueil d’un participant ou suivi d’une action. Ces rapprochements sont des pistes d’enquête, pas des pratiques déjà établies par le rapport. [S001, p. 4]')
h('Des formats à replacer dans leur contexte')
p('La chronologie institutionnelle mentionne, pour les premiers cycles de 2020, trente conférences sur trente jours, puis soixante conférences sur soixante jours. Pour 2021, elle cite un premier congrès, une première Université d’Excellence en octobre et un cent cinquantième webinaire le 23 décembre. Ces repères décrivent des activités annoncées ; ils ne donnent pas un nombre de bénéficiaires distincts ni une mesure de leurs effets. [S001, p. 8]')
p('Le rapport retient donc une lecture prudente : présenter ce que l’association déclare avoir organisé, puis rechercher les programmes, les archives et les retours permettant d’en préciser le déroulement et les suites.')

page('2. Le projet de livre')
h('Raconter une histoire documentée')
p('Le titre de travail est « Le Cercle des Diamants », avec le sous-titre « Histoire, transmission et engagement humain ». Le projet vise à préserver les archives, expliquer les actions et donner une place aux témoignages réellement recueillis. Il doit permettre au lecteur de comprendre les personnes, les décisions et les pratiques derrière les événements. [P01]')
p('L’ouvrage pourrait suivre un parcours simple : les origines du collectif, les formes de transmission, les actions dans les territoires, les partenariats et les enseignements que les sources permettent de dégager. Le plan de douze chapitres constitue une proposition de travail. Son ampleur pourra être ajustée à la matière disponible et aux choix de l’auteur. [P02]')
h('Un livre commencé, encore à enrichir')
p('Le dossier contient une introduction et un premier chapitre pilote en version 0.1. Les onze chapitres suivants restent au stade du plan. Les validations d’auteur sont indiquées comme non reçues dans le suivi. Le chapitre pilote s’appuie principalement sur la présentation S001 ; les archives complémentaires et les entretiens restent à intégrer. [P03]')
p('La priorité est de préparer une fiche autonome de vérification du pilote : chaque fait précis y sera relié à sa source et à sa page. Les questions restantes seront séparées du texte destiné à la lecture. Une nouvelle version datée pourra ensuite être soumise à l’auteur sans remplacer la version initiale.')
h('Une place claire pour chaque contribution')
p('L’auteur conserve la responsabilité éditoriale : choix de l’angle, interprétation, texte retenu et diffusion. Les personnes interrogées apportent des éléments de mémoire et des témoignages attribués. L’Atelier LN-IA organise les sources et prépare les documents. Les choix d’outils restent au service du récit et peuvent être présentés brièvement dans une note de méthode. [P01]')
p('Les photographies, portraits et témoignages retenus devront disposer d’une provenance et d’un périmètre de réutilisation connu. Aucun propos personnel ne sera reconstitué pour combler une lacune. La préparation du livre avance ainsi avec ce qui est établi et avec des questions explicites pour la collecte suivante.')

page('3. Des perspectives à Marrakech')
h('Un repère local à approfondir')
p('La présentation S001 mentionne une présence du Cercle à Marrakech en juin 2023, dans une page intitulée « Présence significative au Forum Africain de l’Entrepreneuriat ». Elle comporte des photographies de cette participation. Ce repère justifie de rechercher des archives locales ; il ne permet pas, à lui seul, de conclure à l’existence actuelle d’une équipe permanente, d’un programme régulier ou d’un partenariat dans la ville. [S001, p. 18]')
h('Une rencontre autour de la mémoire du Cercle')
p('Une première rencontre pourrait présenter l’intention du livre et inviter les personnes disposant de documents ou d’une expérience à contribuer. Elle aurait pour objectif de repérer les sources : programmes, annonces, photographies légendées, comptes rendus et souvenirs pouvant faire l’objet d’un entretien. Son organisation dépendrait de l’accord des interlocuteurs et d’un lieu d’accueil à identifier.')
p('Un compte rendu court permettrait de conserver les sujets abordés, les pièces proposées et les suites convenues. Le livre resterait au centre de la rencontre : comprendre une histoire commune avant de lui donner une forme éditoriale.')
h('Une collecte de témoignages locaux')
p('Une petite série d’entretiens pourrait réunir des personnes ayant préparé ou vécu une action liée au Cercle à Marrakech. Les questions porteraient sur les objectifs, les tâches réalisées, les difficultés, les apprentissages et les traces disponibles. Les témoignages retenus seraient attribués et relus selon les accords de recueil et de réutilisation.')
p('Cette collecte pourrait nourrir le chapitre consacré aux territoires ou une courte étude de cas. Le format dépendrait de la qualité des pièces et de la diversité des points de vue ; il n’est pas nécessaire de promettre dès maintenant un chapitre entier sur Marrakech.')
h('Un atelier de transmission à expérimenter')
p('Un atelier court pourrait ensuite relier le partage du savoir à un besoin exprimé localement : préparer un projet, travailler une compétence de communication ou documenter une expérience associative. Le thème serait choisi avec le public concerné et les intervenants disponibles. Une séance pilote, son support et un retour des participants permettraient de décider d’une éventuelle suite.')

page('4. Une suite progressive et documentée')
h('Commencer par un périmètre limité')
p('La démarche proposée commence par la consolidation du chapitre pilote et le repérage des archives relatives à Marrakech. Une fois les interlocuteurs identifiés, une rencontre de travail pourrait préciser les contributions possibles et choisir une première action. Les établissements d’enseignement, lieux culturels, associations et réseaux professionnels constituent des catégories d’interlocuteurs à explorer ; aucun organisme n’est ici présenté comme partenaire acquis.')
h('Prévoir les moyens avant de s’engager')
p('Pour chaque action envisagée, une fiche courte préciserait le public, l’objectif, le responsable, le lieu, les moyens, les droits de réutilisation et le résultat attendu. Un budget serait établi à partir de besoins réels : salle, déplacements, préparation, enregistrement ou mise en forme. Aucun montant ni financement n’est annoncé dans ce rapport.')
p('La décision de poursuivre pourrait s’appuyer sur des éléments simples : pièces effectivement recueillies, entretiens exploitables avec accord, participation constatée et retours sur la séance pilote. Ces éléments renseigneraient l’avancement du travail ; une mesure d’impact durable demanderait une méthode et un suivi spécifiques.')
h('Prochaine étape proposée')
p('Préparer un dossier court de rencontre à Marrakech comprenant une présentation du livre, quelques pages du chapitre pilote et une liste précise des archives recherchées. L’auteur pourrait alors engager une discussion sur un résultat concret, puis retenir les contributions et les suites utiles.')
h('Références et statut des informations')
for t in [
    'S001 — Association Cercle Des Diamants, présentation institutionnelle fournie en PDF, version 2026, 29 pages physiques. Pages consultées pour ce rapport : 3, 4, 8 et 18. Copie : 01_SOURCES/S001_Presentation_Cercle_Des_Diamants_2026.pdf.',
    'P01 — AGENTS.md, instructions de production du livre, version 0.1 du 9 décembre 2026 : finalité, responsabilité éditoriale et conditions de réutilisation.',
    'P02 — 00_PILOTAGE/CADRAGE-ET-SOMMAIRE.md, plan proposé du livre. P03 — 00_PILOTAGE/SUIVI-CHAPITRES.csv et 03_MANUSCRIT/INTRODUCTION.md, CH01_PILOTE.md, état consulté le 10 décembre 2026.',
    'Les faits attribués à S001 ont le statut DOCUMENTE : ils figurent dans cette source, sans corroboration indépendante établie ici. Les perspectives et la séquence d’action ont le statut PROPOSITION. Ce rapport est soumis à relecture ; aucune validation d’auteur n’est enregistrée pour cette version.'
]:
    para = doc.add_paragraph(t)
    for run in para.runs:
        run.font.size = Pt(10)
doc.core_properties.title = 'Le Cercle des Diamants — Association, livre et perspectives à Marrakech'
doc.core_properties.author = 'Atelier LN-IA — préparé pour Abderrahman EL HISSE'
doc.core_properties.subject = 'Rapport de synthèse pour relecture, 10 décembre 2026'
doc.save(OUT)
print(OUT)
