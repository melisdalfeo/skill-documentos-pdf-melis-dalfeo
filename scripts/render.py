#!/usr/bin/env python3
"""Motor reutilizable de documentos, con contenido JSON; no usa red ni IA."""
import argparse
import json
from decimal import Decimal
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
)
from reportlab.lib.utils import ImageReader

ASSETS = Path(__file__).resolve().parents[1] / "assets"
BLACK, BEIGE, IVORY, PAPER, CARD, BRONZE, INK, MUTED = map(HexColor, [
    '#0D0D0D','#E8D5B5','#F5EBDD','#FCF9F5','#F0E8DC','#B18A58','#252525','#665F57'])
DOMAIN = 'https://melisdalfeo.com/'
for alias, weight in [('MD','Regular'),('MD-SB','Semibold'),('MD-B','Bold')]:
    pdfmetrics.registerFont(TTFont(alias,str(ASSETS / f'OpenSans-{weight}.ttf')))

def money(value):
    n = Decimal(str(value))
    if not n.is_finite():
        raise ValueError('Importe no finito')
    # Mantener los centavos y el signo, sin aritmética de punto flotante.
    n=n.quantize(Decimal('0.01'))
    s=f'{n:,.2f}' if n % 1 else f'{n:,.0f}'
    return '$ ' + s.replace(',','!').replace('.',',').replace('!','.')

def para(text, size=10.5, color=INK, font='MD', leading=None, align=0, markup=False):
    content = str(text) if markup else escape(str(text)).replace('\n','<br/>')
    return Paragraph(content,ParagraphStyle(
        'md',fontName=font,fontSize=size,leading=leading or size*1.38,
        textColor=color,alignment=align,spaceAfter=0))

def fit_image(path,width,height):
    if not path.is_file(): raise FileNotFoundError(path)
    iw,ih=ImageReader(str(path)).getSize()
    scale=min(width/iw,height/ih)
    return Image(str(path),width=iw*scale,height=ih*scale)

def add_table(rows,widths,style):
    table=Table(rows,colWidths=widths,hAlign='LEFT')
    table.setStyle(TableStyle(style))
    return table

def render(data, output, base):
    format_name=data.get('formato','a4')
    if format_name not in ('a4','16:9'):
        raise ValueError('formato debe ser a4 o 16:9')
    wide=format_name=='16:9'
    pw,ph=(960,540) if wide else A4
    margin=36
    width=pw-margin*2
    doc=SimpleDocTemplate(
        str(output),pagesize=(pw,ph),leftMargin=margin,rightMargin=margin,
        topMargin=70,bottomMargin=48,title=data['titulo'],
        author='Melis D’Alfeo · Soluciones Tecnológicas')
    # SimpleDocTemplate agrega 6 pt de padding a ambos lados del frame.
    width-=12
    def decorate(c,d):
        c.saveState()
        c.setFillColor(PAPER);c.rect(0,0,pw,ph,fill=1,stroke=0)
        c.setFillColor(BLACK);c.rect(0,ph-62,pw,62,fill=1,stroke=0)
        logo=ASSETS/'logo-horizontal-beige.png'
        iw,ih=ImageReader(str(logo)).getSize()
        height=49; lw=height*iw/ih
        c.drawImage(str(logo),margin,ph-56,width=lw,height=height,mask='auto')
        c.setFillColor(BEIGE); c.setFont('MD-SB',9)
        c.drawRightString(pw-margin,ph-25,str(data.get('fecha','')))
        c.setFillColor(BLACK);c.rect(0,0,pw,34,fill=1,stroke=0)
        c.setFont('MD-SB',9);c.setFillColor(BEIGE);c.drawString(margin,13,'melisdalfeo.com')
        c.linkURL(DOMAIN,(margin,8,margin+110,25),relative=0)
        c.setFont('MD',8.5);c.setFillColor(IVORY)
        c.drawRightString(pw-margin,13,f'{data.get("pie","Soluciones Tecnológicas")}   |   {d.page}')
        c.restoreState()
    story=[]
    title=[para(data.get('tipo','DOCUMENTO').upper(),9,BEIGE,'MD-B'),
           Spacer(1,4),para(data['titulo'],25,IVORY,'MD-B',31)]
    for key in ('cliente','subtitulo'):
        if data.get(key): title.extend([Spacer(1,3),para(data[key],11,BEIGE,'MD-SB')])
    story += [add_table([[title]],[width],[('BACKGROUND',(0,0),(-1,-1),BLACK),
             ('LEFTPADDING',(0,0),(-1,-1),15),('RIGHTPADDING',(0,0),(-1,-1),15),
             ('TOPPADDING',(0,0),(-1,-1),13),('BOTTOMPADDING',(0,0),(-1,-1),15)]),Spacer(1,14)]
    for b in data['bloques']:
        k=b['tipo']
        if k=='seccion':
            heading=para(b['texto'],14,INK,'MD-B',19);heading.keepWithNext=True
            story.extend([heading,Spacer(1,5)])
        elif k=='texto':
            story.extend([para(b['texto']),Spacer(1,9)])
        elif k=='lista':
            for item in b['items']:
                story.append(para('• '+str(item)))
                story.append(Spacer(1,3))
            story.append(Spacer(1,7))
        elif k=='tarjeta':
            left=[]
            if b.get('etiqueta'): left.append(para(b['etiqueta'],9,MUTED,'MD-B'))
            left.append(para(b['titulo'],18,INK,'MD-B',24))
            if b.get('detalle'): left.append(para(b['detalle'],10,MUTED))
            items=b.get('items')
            if items is not None:
                amounts=[Decimal(str(i['importe'])) for i in items]
                for item, amount in zip(items,amounts):
                    left.append(para(f'{item["concepto"]}: {money(amount)}',10,INK,'MD-SB'))
                headline='TOTAL ESTIMADO · '+b.get('moneda','ARS')
                value=money(sum(amounts,Decimal(0)))
            else:
                headline=b.get('leyenda_valor','')
                value=str(b.get('valor',''))
            right=[para(headline,9,BEIGE,'MD-SB',align=TA_RIGHT),Spacer(1,5),
                   para(value,23,IVORY,'MD-B',30,TA_RIGHT)]
            card=add_table([[left,right]],[width*0.62,width*0.38],[
                ('BACKGROUND',(0,0),(0,0),CARD),('BACKGROUND',(1,0),(1,0),BLACK),
                ('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LINEBEFORE',(0,0),(0,0),5,BRONZE),
                ('LEFTPADDING',(0,0),(-1,-1),14),('RIGHTPADDING',(0,0),(-1,-1),14),
                ('TOPPADDING',(0,0),(-1,-1),12),('BOTTOMPADDING',(0,0),(-1,-1),12)])
            story.extend([KeepTogether([card]),Spacer(1,9)])
        elif k=='tabla':
            heads=b['encabezados']; n=len(heads)
            if not n or any(len(row)!=n for row in b['filas']):
                raise ValueError('Tabla: todas las filas deben tener tantas celdas como encabezados')
            data_rows=[[para(x,9,IVORY,'MD-B') for x in heads]]
            data_rows += [[para(x,9) for x in row] for row in b['filas']]
            tb=Table(data_rows,colWidths=[width/n]*n,repeatRows=1,hAlign='LEFT')
            tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),BLACK),
                ('ROWBACKGROUNDS',(0,1),(-1,-1),[CARD,PAPER]),('VALIGN',(0,0),(-1,-1),'TOP'),
                ('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),
                ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
            story.extend([tb,Spacer(1,10)])
        elif k=='imagen':
            p=Path(b['ruta']); p=p if p.is_absolute() else base/p
            image=fit_image(p,width,ph*0.55)
            blocks=[image]
            if b.get('leyenda'):blocks += [Spacer(1,4),para(b['leyenda'],9,MUTED)]
            story.extend([KeepTogether(blocks),Spacer(1,9)])
        elif k=='nota':
            contents=[para(b.get('titulo','Nota'),11,INK,'MD-B'),para(b['texto'],10)]
            story.extend([add_table([[contents]],[width],[('BACKGROUND',(0,0),(-1,-1),BEIGE),
                ('LEFTPADDING',(0,0),(-1,-1),12),('RIGHTPADDING',(0,0),(-1,-1),12),
                ('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]),Spacer(1,9)])
        elif k=='fuente':
            url=b['url']
            if not url.startswith(('https://','http://')):
                raise ValueError('Solo se permiten enlaces http/https')
            story.extend([para('<link href='+quoteattr(url)+'>'+escape(b['texto'])+'</link>',
                               9,INK,'MD-SB',markup=True),Spacer(1,6)])
        elif k=='salto':
            story.append(PageBreak())
        else: raise ValueError('Tipo de bloque no soportado: '+k)
    output.parent.mkdir(parents=True,exist_ok=True)
    doc.build(story,onFirstPage=decorate,onLaterPages=decorate)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('json',type=Path);p.add_argument('pdf',type=Path)
    args=p.parse_args()
    render(json.loads(args.json.read_text(encoding='utf-8')),args.pdf,args.json.resolve().parent)
