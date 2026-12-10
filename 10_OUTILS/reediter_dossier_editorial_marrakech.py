from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

r=Path(__file__).resolve().parents[1]
base=r/'00_PILOTAGE/Dossier-Editorial-Cercle-Des-Diamants-LN-IA'
dest=r/'00_PILOTAGE/Dossier-Editorial-Cercle-Des-Diamants-LN-IA-Marrakech-2026-12-10'
d=Document(base.with_suffix('.docx'))
paras=d.paragraphs
# Replace the existing cover page; leave its page break and all body structures.
for p in paras[:3]:
    p._p.getparent().remove(p._p)
image=paras[3]
image.clear()
image.alignment=WD_ALIGN_PARAGRAPH.CENTER
image.paragraph_format.space_before=Pt(0)
image.paragraph_format.space_after=Pt(4)
image.paragraph_format.line_spacing=1
shape=image.add_run().add_picture(str(r/'Couverture-Le-Cercle-des-Diamants-Marrakech.png'),width=Inches(5.3))
shape._inline.docPr.set('descr','Couverture Le Cercle des Diamants, Histoire, transmission et engagement humain, Abderrahman EL HISSE, évocation de Marrakech.')
caption=paras[4]
caption.clear()
caption.alignment=WD_ALIGN_PARAGRAPH.CENTER
caption.paragraph_format.space_after=Pt(0)
caption.add_run('Dossier éditorial — Réédition Marrakech\nVersion de travail 0.2 — 10 décembre 2026').font.size=Pt(10)

new1='La couverture intégrée à cette réédition est l’image « Couverture-Le-Cercle-des-Diamants-Marrakech.png », fournie par l’auteur. Elle associe un fond bleu profond, des lettres dorées, un cercle de facettes et une évocation visuelle de Marrakech. Elle constitue une proposition graphique pour le projet de livre.'
new2='Le titre, le sous-titre et le nom de l’auteur donnent la priorité au livre. L’image porte les signatures visuelles Cercle des Diamants et LN-IA ; leur présence ne constitue pas une approbation institutionnelle du projet. La tranche, la quatrième et les spécifications d’impression restent à préparer selon le manuscrit final et le gabarit de l’imprimeur.'
replacements={
 'Version de travail 0.1 — 9 décembre 2026':'Version de travail 0.2 — Réédition du 10 décembre 2026',
}
for p in d.paragraphs:
    t=p.text
    if t.startswith('La couverture retenue associe'):p.text=new1
    elif t.startswith('Le titre, le sous-titre et la signature de l’auteur'):p.text=new2
    elif t in replacements:p.text=replacements[t]
    elif t.startswith('Projet de livre porté par') and 'Version de travail du 9 décembre 2026.' in t:
        p.text=t.replace('Version de travail du 9 décembre 2026.','Réédition de travail du 10 décembre 2026, à partir du dossier du 9 décembre 2026.')
for sec in d.sections:
    for p in sec.footer.paragraphs:
        for run in p.runs:
            if 'Version de travail 0.1' in run.text:run.text=run.text.replace('Version de travail 0.1','Version de travail 0.2')
d.core_properties.title='Dossier éditorial — Le Cercle des Diamants — Réédition Marrakech'
d.core_properties.subject='Réédition du 10 décembre 2026 avec couverture Marrakech — Validation auteur non reçue'
d.save(dest.with_suffix('.docx'))
md=base.with_suffix('.md').read_text('utf-8-sig')
md=md.replace('Version de travail 0.1 — 9 décembre 2026','Version de travail 0.2 — Réédition du 10 décembre 2026')
old1='La couverture retenue associe un fond bleu profond, des lettres dorées et une composition de facettes en cercle. Un livre ouvert et une évocation architecturale marocaine accompagnent le motif. Il s’agit d’une illustration originale, sans représentation d’un lieu d’événement identifié.'
old2='Le titre, le sous-titre et la signature de l’auteur donnent la priorité au sujet du livre. La mention Atelier LN-IA identifie votre lieu de production. La face avant existe en PNG et en PDF au format 16 × 24 cm. La tranche et la quatrième de couverture seront composées lorsque le manuscrit, le nombre de pages et les indications de l’imprimeur seront fixés.'
md=md.replace(old1,new1).replace(old2,new2).replace('Version de travail du 9 décembre 2026.','Réédition de travail du 10 décembre 2026, à partir du dossier du 9 décembre 2026.')
dest.with_suffix('.md').write_text(md,encoding='utf-8')
print(dest.with_suffix('.docx'))
