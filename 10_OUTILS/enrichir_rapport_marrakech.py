from pathlib import Path
import csv, shutil
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

root = Path(__file__).resolve().parents[1]
target = root/'00_PILOTAGE/Rapport-Association-Livre-Perspectives-Marrakech-2026-12-10.docx'
work = root/'04_VALIDATION/RAPPORT-MARRAKECH-COUVERTURE-LIENS-2026-12-10'
work.mkdir(exist_ok=True)
backup = work/'Rapport-avant-integration-couverture.docx'
if not backup.exists():
    shutil.copy2(target, backup)
doc = Document(backup)
sec = doc.sections[0]
sec.different_first_page_header_footer = True
first = doc.paragraphs[0]
cover = first.insert_paragraph_before()
cover.alignment = WD_ALIGN_PARAGRAPH.CENTER
cover.paragraph_format.space_before = Pt(0)
cover.paragraph_format.space_after = Pt(0)
cover.paragraph_format.line_spacing = 1
cover.add_run().add_picture(str(root/'Couverture-Le-Cercle-des-Diamants-Marrakech.png'), width=Inches(5.5))
first.paragraph_format.page_break_before = True

def link(p, label, url, size=10.5):
    el = OxmlElement('w:hyperlink')
    el.set(qn('r:id'), p.part.relate_to(url, RT.HYPERLINK, is_external=True))
    run = OxmlElement('w:r')
    pr = OxmlElement('w:rPr')
    for tag, val in [('color','155F83'), ('u','single'), ('sz',str(int(size*2)))]:
        e=OxmlElement('w:'+tag); e.set(qn('w:val'),val); pr.append(e)
    fonts=OxmlElement('w:rFonts')
    fonts.set(qn('w:ascii'),'Times New Roman');fonts.set(qn('w:hAnsi'),'Times New Roman');pr.append(fonts)
    run.append(pr);t=OxmlElement('w:t');t.text=label;run.append(t);el.append(run);p._p.append(el)

rows=list(csv.DictReader((root/'02_RECHERCHE/Registre-sources-web.csv').open(encoding='utf-8-sig'),delimiter=';'))
groups=[('Annexe — Références en ligne',rows[:14]),('Références en ligne — suite',rows[14:29]),('Replays vidéo',rows[29:])]
for idx,(title,entries) in enumerate(groups):
    doc.add_page_break()
    doc.add_heading(title,1)
    desc = ('Les 42 références ci-dessous reprennent le registre du projet : sites, réseaux, presse, événements et replays. Les titres sont cliquables. Les états d’accès sont ceux du registre du 9 décembre 2026 ; ils ne constituent pas une vérification nouvelle ni un inventaire exhaustif des archives de l’association.' if idx==0 else 'Les liens conservent leur état documentaire du 9 décembre 2026.' if idx==1 else 'Ces 13 liens ont été repérés dans la page des rediffusions. Les vidéos n’ont pas été visionnées pour ce rapport ; leurs titres sont des repères de recherche.')
    p=doc.add_paragraph(desc)
    for run in p.runs: run.font.size=Pt(10)
    for x in entries:
        p=doc.add_paragraph()
        p.paragraph_format.space_after=Pt(0)
        p.paragraph_format.line_spacing=1
        p.paragraph_format.keep_with_next=True
        link(p,x['id']+' — '+x['titre'],x['url_retenue'])
        p=doc.add_paragraph('État : '+x['statut_verification']+'.')
        p.paragraph_format.space_after=Pt(6)
        p.paragraph_format.line_spacing=1
        for run in p.runs:run.font.size=Pt(9)

# Metadata retained; Word uses native headings for the PDF outline.
doc.core_properties.subject='Rapport de synthèse avec couverture et 42 références cliquables — 10 décembre 2026'
target=target.with_name(target.stem+'-Couverture-Liens.docx')
doc.save(target)
print(target)
print('Liens externes',len([r for r in doc.part.rels.values() if r.reltype==RT.HYPERLINK]))
