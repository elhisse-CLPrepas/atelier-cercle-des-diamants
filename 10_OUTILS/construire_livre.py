#!/usr/bin/env python3
"""Construire le manuscrit Word du pack LN-IA à partir des fichiers Markdown.

Utilisation : python 10_OUTILS/construire_livre.py
Dépendance : python-docx. Aucun appel réseau. Aucun original écrasé.
"""
from pathlib import Path
import re
import argparse

from docx import Document
from docx.shared import Cm, Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT


def hyperlink(paragraph, label, url):
    link = OxmlElement('w:hyperlink')
    link.set(qn('r:id'), paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True))
    run = OxmlElement('w:r')
    props = OxmlElement('w:rPr')
    color = OxmlElement('w:color')
    color.set(qn('w:val'), '155F83')
    props.append(color)
    underline = OxmlElement('w:u')
    underline.set(qn('w:val'), 'single')
    props.append(underline)
    run.append(props)
    text = OxmlElement('w:t')
    text.text = label
    run.append(text)
    link.append(run)
    paragraph._p.append(link)


def inline(paragraph, text):
    pattern = re.compile(r'\[([^\]]+)\]\(([^)]+)\)|`([^`]+)`')
    start = 0
    for match in pattern.finditer(text):
        paragraph.add_run(text[start:match.start()])
        if match.group(3):
            run = paragraph.add_run(match.group(3))
            run.font.name = 'Consolas'
            run.font.size = Pt(10)
        else:
            hyperlink(paragraph, match.group(1), match.group(2))
        start = match.end()
    paragraph.add_run(text[start:])


def setup_document(title, book=False):
    doc = Document()
    sec = doc.sections[0]
    if book:
        sec.page_width = Cm(16)
        sec.page_height = Cm(24)
        sec.top_margin = Cm(1.6)
        sec.bottom_margin = Cm(1.7)
        sec.left_margin = Cm(1.7)
        sec.right_margin = Cm(1.7)
    else:
        sec.page_width = Inches(8.5)
        sec.page_height = Inches(11)
        sec.top_margin = sec.bottom_margin = Inches(1)
        sec.left_margin = sec.right_margin = Inches(1)
    sec.header_distance = Cm(.65)
    sec.footer_distance = Cm(.7)
    for name in ['Normal', 'Title', 'Subtitle', 'Heading 1', 'Heading 2', 'Heading 3', 'List Bullet', 'List Number', 'Caption', 'Header', 'Footer']:
        style = doc.styles[name]
        style.font.name = 'Times New Roman'
        style.font.color.rgb = RGBColor(0, 0, 0)
        rfonts = style.element.get_or_add_rPr().get_or_add_rFonts()
        for attr in ['asciiTheme', 'hAnsiTheme', 'eastAsiaTheme', 'cstheme']:
            rfonts.attrib.pop(qn('w:' + attr), None)
        rfonts.set(qn('w:ascii'), 'Times New Roman')
        rfonts.set(qn('w:hAnsi'), 'Times New Roman')
    normal = doc.styles['Normal']
    normal.font.size = Pt(12)
    normal.paragraph_format.line_spacing = 1.1
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.widow_control = True
    doc.styles['Title'].font.size = Pt(19)
    doc.styles['Subtitle'].font.size = Pt(13)
    for lev, size in [(1,17),(2,15),(3,13)]:
        style = doc.styles[f'Heading {lev}']
        style.font.size = Pt(size)
        style.paragraph_format.space_before = Pt(12)
        style.paragraph_format.space_after = Pt(6)
        style.paragraph_format.keep_with_next = True
    for border in doc.styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'):
        border.set(qn('w:val'), 'nil')
    for name in ['List Bullet', 'List Number']:
        doc.styles[name].font.size = Pt(12)
        doc.styles[name].paragraph_format.space_after = Pt(4)
    for name in ['Header','Footer']:
        doc.styles[name].font.size = Pt(9)
    sec.different_first_page_header_footer = True
    head = sec.header.paragraphs[0]
    head.text = 'LE CERCLE DES DIAMANTS'
    foot = sec.footer.paragraphs[0]
    foot.text = 'Atelier LN-IA — Version de travail 0.1'
    tab = OxmlElement('w:ptab')
    for k,v in [('alignment','right'),('relativeTo','margin'),('leader','none')]:
        tab.set(qn('w:'+k),v)
    foot.add_run()._r.append(tab)
    field=OxmlElement('w:fldSimple')
    field.set(qn('w:instr'),'PAGE')
    foot._p.append(field)
    doc.core_properties.title = title
    doc.core_properties.author = 'Abderrahman EL HISSE'
    doc.core_properties.subject = 'Projet éditorial du Cercle des Diamants, Atelier LN-IA'
    doc.core_properties.keywords = 'LN-IA, Cercle des Diamants, mémoire associative, livre'
    return doc


def add_table(doc, rows):
    ncols = max(len(r) for r in rows)
    table = doc.add_table(rows=1, cols=ncols)
    table.autofit = False
    sec = doc.sections[-1]
    usable = sec.page_width - sec.left_margin - sec.right_margin
    weights = {2:[.32,.68],3:[.23,.39,.38],4:[.2,.25,.3,.25],5:[.17,.18,.2,.22,.23]}.get(ncols,[1/ncols]*ncols)
    for col,w in zip(table.columns,weights):
        col.width = int(usable*w)
    for ridx, row in enumerate(rows):
        cells = table.rows[0].cells if ridx == 0 else table.add_row().cells
        for idx, (cell,w) in enumerate(zip(cells,weights)):
            cell.width = int(usable*w)
            cell.vertical_alignment = 0
            p = cell.paragraphs[0]
            inline(p, row[idx] if idx<len(row) else '')
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.02
            p.paragraph_format.keep_with_next = ridx==0
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)
                run.bold = ridx==0
            tcpr = cell._tc.get_or_add_tcPr()
            borders=OxmlElement('w:tcBorders')
            for side in ['top','left','bottom','right']:
                edge=OxmlElement('w:'+side)
                edge.set(qn('w:val'),'single')
                edge.set(qn('w:sz'),'4')
                edge.set(qn('w:color'),'D9D9D9')
                borders.append(edge)
            tcpr.append(borders)
            margin=OxmlElement('w:tcMar')
            for side in ['top','left','bottom','right']:
                edge=OxmlElement('w:'+side)
                edge.set(qn('w:w'),'80')
                edge.set(qn('w:type'),'dxa')
                margin.append(edge)
            tcpr.append(margin)
            if ridx==0:
                shade=OxmlElement('w:shd')
                shade.set(qn('w:fill'),'E9EEF1')
                tcpr.append(shade)
        trpr=table.rows[ridx]._tr.get_or_add_trPr()
        no_split=OxmlElement('w:cantSplit')
        trpr.append(no_split)
        if ridx==0:
            repeat=OxmlElement('w:tblHeader')
            trpr.append(repeat)
    doc.add_paragraph().paragraph_format.space_after=Pt(0)


def add_markdown(doc, text, skip_first_title=False):
    lines=text.splitlines()
    i=0
    skipped=False
    active_num=None
    def restart_numbering():
        numbering=doc.part.numbering_part.element
        style_num=doc.styles['List Number'].element.xpath('./w:pPr/w:numPr/w:numId')[0].get(qn('w:val'))
        parent=next(x for x in numbering.findall(qn('w:num')) if x.get(qn('w:numId'))==style_num)
        abstract=parent.find(qn('w:abstractNumId')).get(qn('w:val'))
        new_id=max(int(x.get(qn('w:numId'))) for x in numbering.findall(qn('w:num')))+1
        num=OxmlElement('w:num');num.set(qn('w:numId'),str(new_id))
        aid=OxmlElement('w:abstractNumId');aid.set(qn('w:val'),abstract);num.append(aid)
        level=OxmlElement('w:lvlOverride');level.set(qn('w:ilvl'),'0')
        start=OxmlElement('w:startOverride');start.set(qn('w:val'),'1');level.append(start);num.append(level)
        numbering.append(num)
        return new_id
    while i<len(lines):
        line=lines[i].strip()
        if not line:
            i+=1;continue
        if not re.match(r'^\d+\.\s+',line):
            active_num=None
        if line.startswith('```'):
            i+=1
            code=[]
            while i<len(lines) and not lines[i].strip().startswith('```'):
                code.append(lines[i]);i+=1
            p=doc.add_paragraph('\n'.join(code))
            for run in p.runs:
                run.font.name='Consolas';run.font.size=Pt(9)
            i+=1;continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                r=[x.strip() for x in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?',c.replace(' ','')) for c in r):rows.append(r)
                i+=1
            add_table(doc,rows);continue
        m=re.match(r'^(#{1,6})\s+(.+)',line)
        if m:
            if skip_first_title and len(m.group(1))==1 and not skipped:
                skipped=True;i+=1;continue
            level=min(3,len(m.group(1)))
            p=doc.add_heading(m.group(2),level=level)
            if m.group(2).startswith('Partie III'):
                p.paragraph_format.page_break_before=True
            i+=1;continue
        if re.match(r'^[-*]\s+',line):
            p=doc.add_paragraph(style='List Bullet');inline(p,line[2:])
        elif re.match(r'^\d+\.\s+',line):
            p=doc.add_paragraph(style='List Number');inline(p,re.sub(r'^\d+\.\s+','',line))
            if active_num is None:
                active_num=restart_numbering()
            numpr=p._p.get_or_add_pPr().get_or_add_numPr()
            numpr.get_or_add_ilvl().val=0
            numpr.get_or_add_numId().val=active_num
        elif line in ['---','***']:
            pass
        else:
            paragraph=[line]
            while i+1<len(lines) and lines[i+1].strip() and not re.match(r'^(#|\||[-*] |\d+\. |```)',lines[i+1].strip()):
                i+=1;paragraph.append(lines[i].strip())
            p=doc.add_paragraph();inline(p,' '.join(paragraph))
        i+=1


def build_manuscript(root, output=None):
    sources=[root/'03_MANUSCRIT/INTRODUCTION.md',root/'03_MANUSCRIT/CH01_PILOTE.md']
    extras=sorted((root/'03_MANUSCRIT').glob('CH[0-9][0-9]_TEXTE.md'))
    sources.extend(extras)
    doc=setup_document('Le Cercle des Diamants — Manuscrit de travail',book=True)
    cover=root/'05_EDITION/Couverture-Cercle-Des-Diamants-LN-IA.png'
    if cover.exists():
        p=doc.add_paragraph()
        p.alignment=WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after=Pt(0)
        p.add_run().add_picture(str(cover),width=Cm(12.6))
        doc.add_page_break()
    doc.add_heading('Le Cercle des Diamants',0)
    doc.add_paragraph('Histoire, transmission et engagement humain',style='Subtitle')
    doc.add_paragraph('Abderrahman EL HISSE\nAtelier LN-IA')
    doc.add_paragraph('Manuscrit de travail V0.1\n9 décembre 2026')
    doc.add_heading('État du texte',1)
    doc.add_paragraph('Cette version rassemble une introduction et un premier chapitre pilote. Le plan complet figure dans le dossier éditorial. Les chapitres suivants seront rédigés à partir des archives et des entretiens effectivement recueillis.')
    doc.add_paragraph('Le projet est porté par l’auteur dans l’Atelier LN-IA. Aucune approbation institutionnelle du livre n’est établie dans les pièces disponibles.')
    doc.add_heading('Sommaire de cette version',1)
    doc.add_paragraph('Introduction\nChapitre 1 — D’une initiative citoyenne à une association\nRéférence principale et mode de lecture des sources')
    for source in sources:
        if source.exists():
            doc.add_page_break()
            add_markdown(doc,source.read_text(encoding='utf-8'))
    doc.add_page_break()
    doc.add_heading('Référence principale',1)
    doc.add_paragraph('S001 — Association Cercle Des Diamants. Présentation institutionnelle fournie par l’auteur, version 2026, 29 pages. Fichier conservé dans 01_SOURCES. Les références du manuscrit utilisent l’ordre physique des pages et non leur numérotation imprimée.')
    doc.add_paragraph('Les pages web complémentaires sont recensées dans 02_RECHERCHE. Les textes de cette première version reposent principalement sur S001. Les citations et interprétations seront revues lors de l’intégration des entretiens.')
    dest=output or root/'05_EDITION/Manuscrit-Cercle-Des-Diamants-V0-1.docx'
    if dest.exists() and output is None:
        from datetime import datetime
        dest=dest.with_name(dest.stem+'-'+datetime.now().strftime('%Y%m%d-%H%M%S')+'.docx')
    doc.save(dest)
    return dest


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--racine',type=Path,default=Path(__file__).resolve().parents[1])
    args=parser.parse_args()
    print(build_manuscript(args.racine.resolve()))
