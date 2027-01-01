#!/usr/bin/env python3
"""Renderizador do material complementar de Pensamentos Aleatórios."""
import argparse
import json
import os
from pathlib import Path
import re
from urllib.parse import urlparse, parse_qsl, urlencode, urlunparse
from xml.sax.saxutils import escape, quoteattr

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

W, H = A4
M = 48
CW = W - 2*M
LIMIT = H - 54
NAVY = HexColor("#203943")
TEAL = HexColor("#427A77")
INK = HexColor("#20262B")
MUTED = HexColor("#54616B")
PAPER = HexColor("#F2EEE4")
RULE = HexColor("#879A9B")
LINK = HexColor("#344E60")
AUTHOR = "Osvaldo L. Santos-Pereira, PhD"
AFFIL = "Instituto de Física, Universidade Federal do Rio de Janeiro (UFRJ)"
CONTACT = "olsp@if.ufrj.br · ORCID: 0000-0003-2231-517X"


def register_fonts():
    font_dir = Path(os.environ.get("DEJAVU_FONT_DIR", "/usr/share/fonts/truetype/dejavu"))
    for name, file in {"Serif": "DejaVuSerif.ttf", "SerifBold": "DejaVuSerif-Bold.ttf",
                       "Sans": "DejaVuSans.ttf", "SansBold": "DejaVuSans-Bold.ttf"}.items():
        p = font_dir / file
        if not p.is_file():
            raise ValueError(f"Fonte ausente: {p}. Defina DEJAVU_FONT_DIR.")
        pdfmetrics.registerFont(TTFont(name, str(p)))
    pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="SerifBold")


def style(name, font, size, leading, color, alignment=TA_LEFT, **kw):
    return ParagraphStyle(name, fontName=font, fontSize=size, leading=leading,
                          textColor=color, alignment=alignment, spaceAfter=0, **kw)


def parse_time(t):
    if not isinstance(t, str) or not re.fullmatch(r"(?:\d+:)?\d{1,2}:[0-5]\d", t):
        raise ValueError(f"Timestamp inválido: {t!r}")
    values = list(map(int, t.split(":")))
    if len(values) == 3 and values[1] > 59:
        raise ValueError(f"Timestamp inválido: {t}")
    return sum(n*60**i for i, n in enumerate(reversed(values)))


def valid_url(s):
    return isinstance(s, str) and urlparse(s).scheme in ("http", "https") and bool(urlparse(s).netloc)


def text_fields(d):
    fields = [d["resumo"]]
    for ch in d["capitulos"]:
        fields.extend([ch["legenda"], *ch["paragrafos"]])
    for er in d.get("erratas", []):
        fields.extend([er["correcao"], er["justificativa"]])
    return fields


def validate(d, base, model):
    for key in ["episodio", "titulo", "edicao", "video", "figura_capa", "resumo",
                "capitulos", "referencias", "data_consulta"]:
        if key not in d:
            raise ValueError(f"Campo ausente: {key}")
    if not isinstance(d["episodio"], int) or (not model and d["episodio"] < 1):
        raise ValueError("Número de episódio inválido.")
    if not all(isinstance(d[k], str) and d[k].strip() for k in ("titulo", "edicao", "resumo")):
        raise ValueError("Título, edição e resumo são obrigatórios.")
    if not model:
        if not valid_url(d["video"]) or not d["data_consulta"] or not d.get("transcricao_fonte"):
            raise ValueError("Episódio real exige vídeo, data de consulta e fonte da transcrição.")
    if not d["capitulos"] or not d["referencias"]:
        raise ValueError("Capítulos e referências são obrigatórios.")
    paths = [d["figura_capa"]]
    times = []
    for ch in d["capitulos"]:
        if not ch["titulo"] or not ch["legenda"] or not ch["paragrafos"] or not all(ch["paragrafos"]):
            raise ValueError("Capítulo incompleto.")
        paths.append(ch["figura"])
        if not model:
            times.append(parse_time(ch["timestamp"]))
    if times != sorted(set(times)):
        raise ValueError("Timestamps dos capítulos devem ser distintos e crescentes.")
    if not model and any(not p or not (base/p).is_file() for p in paths):
        raise ValueError("Capa e todos os capítulos devem incluir imagens existentes.")
    for er in d.get("erratas", []):
        if not all(er.get(k) for k in ["trecho", "correcao", "justificativa"]):
            raise ValueError("Errata exige trecho, correção e justificativa.")
        if "timestamp" not in er:
            raise ValueError("Errata exige timestamp ou valor nulo explicitamente.")
        if er["timestamp"] is not None:
            parse_time(er["timestamp"])
        if not re.search(r"\[\d+(?:\s*,\s*\d+)*\]", er["correcao"]+" "+er["justificativa"]):
            raise ValueError("Errata exige referência numérica.")
    if any(not r.get("descricao") or not valid_url(r.get("url")) for r in d["referencias"]):
        raise ValueError("Referência incompleta ou URL inválida.")
    first = []
    for field in text_fields(d):
        for group in re.findall(r"\[(\d+(?:\s*,\s*\d+)*)\]", field):
            for n in map(int, re.split(r"\s*,\s*", group)):
                if n not in first:
                    first.append(n)
    if first != list(range(1, len(d["referencias"])+1)):
        raise ValueError(f"Referências citadas em ordem de primeira aparição: {first}; esperado {list(range(1, len(d['referencias'])+1))}.")


def video_time_url(video, timestamp):
    u = urlparse(video)
    q = [(k,v) for k,v in parse_qsl(u.query) if k not in ("t", "start")]
    q.append(("t", str(parse_time(timestamp))+"s"))
    return urlunparse(u._replace(query=urlencode(q)))


class Document:
    def __init__(self, data, base, output, model):
        self.d, self.base, self.model = data, base, model
        self.c = Canvas(str(output), pagesize=A4)
        self.c.setTitle("Pensamentos Aleatórios | "+("Modelo editorial" if model else f"EP {data['episodio']:02d} — {data['titulo']}"))
        self.c.setAuthor(AUTHOR)
        self.episode = "MODELO" if model else f"EP {data['episodio']:02d}"
        self.page = 0
        self.body = style("body", "Serif", 12.1, 18.2, INK, TA_JUSTIFY)
        self.caption = style("caption", "Sans", 9, 12.4, MUTED)
        self.title = style("title", "SerifBold", 23, 27, NAVY)
        self.cover_title = style("cover", "SerifBold", 34, 39, NAVY)
        self.ref = style("ref", "Serif", 9, 13.2, INK, leftIndent=23, firstLineIndent=-23, splitLongWords=True)

    def paragraph(self, content, y, st, width=CW, x=M, bottom=LIMIT, raw=False):
        p = Paragraph(content if raw else escape(content), st)
        _, h = p.wrap(width, H)
        if y+h > bottom:
            raise ValueError(f"Estouro de página {self.page}: {content[:65]!r}. Enxugue ou divida o conteúdo.")
        p.drawOn(self.c, x, H-y-h)
        return y+h

    def line(self, x, y, text, font="Sans", size=9, color=MUTED, align="left"):
        self.c.setFillColor(color)
        self.c.setFont(font, size)
        {"left": self.c.drawString, "right": self.c.drawRightString, "center": self.c.drawCentredString}[align](x, H-y, text)

    def begin(self, right, url=None):
        self.page += 1
        self.line(M, 32, "PENSAMENTOS ALEATÓRIOS  /  "+self.episode, "SansBold", 8.5, NAVY)
        self.line(W-M, 32, right, "Sans", 8.5, NAVY, "right")
        if url:
            self.c.linkURL(url, (W-M-72, H-36, W-M, H-23), relative=0, thickness=0)
        self.c.setLineWidth(.45)
        self.c.setStrokeColor(RULE)
        for y in (40, H-40):
            self.c.line(M, H-y, W-M, H-y)
        self.line(W/2, H-23, str(self.page), "Sans", 9, MUTED, "center")

    def finish(self):
        self.c.showPage()

    def figure(self, file, y, h):
        self.c.setFillColor(PAPER)
        self.c.roundRect(M, H-y-h, CW, h, 9, fill=1, stroke=0)
        if file:
            img = ImageReader(str(self.base/file))
            iw, ih = img.getSize()
            scale = min((CW-20)/iw, (h-20)/ih)
            ww, hh = iw*scale, ih*scale
            self.c.drawImage(img, M+(CW-ww)/2, H-y-h+(h-hh)/2, ww, hh, mask="auto")
        elif self.model:
            # Esquema genérico apenas para demonstrar o espaço reservado à figura.
            self.c.setStrokeColor(HexColor("#E5DDCF"))
            self.c.setLineWidth(.35)
            for x in range(12, int(CW)-10, 20):
                self.c.line(M+x, H-y-12, M+x, H-y-h+12)
            for yy in range(12, int(h)-10, 20):
                self.c.line(M+12, H-y-yy, W-M-12, H-y-yy)
            labels = ("Tema", "Evidências", "Interpretação")
            centers = [M+CW*.19, M+CW*.5, M+CW*.81]
            yc = H-y-h/2
            self.c.setStrokeColor(TEAL)
            self.c.setLineWidth(1.7)
            self.c.setFillColor(HexColor("#E3EBE5"))
            for a,b in zip(centers,centers[1:]):
                self.c.line(a+51,yc,b-51,yc)
            for x, label in zip(centers,labels):
                self.c.setFillColor(HexColor("#E3EBE5"))
                self.c.roundRect(x-51,yc-26,102,52,7,fill=1,stroke=1)
                self.line(x,H-yc+4,label,"SansBold",10,NAVY,"center")
        else:
            raise ValueError("Figura obrigatória.")

    def cover(self):
        self.begin("MATERIAL COMPLEMENTAR")
        self.line(M, 85, "PENSAMENTOS ALEATÓRIOS  ·  "+("MODELO EDITORIAL" if self.model else f"EPISÓDIO {self.d['episodio']:02d}"), "SansBold", 10, LINK)
        y = self.paragraph(self.d["titulo"], 102, self.cover_title)
        y += 16
        for t, f, s, color in [(AUTHOR,"SansBold",10,NAVY),(AFFIL,"Sans",9,MUTED),(CONTACT,"Sans",9,MUTED),(self.d["edicao"],"Sans",9,MUTED)]:
            self.line(M,y,t,f,s,color)
            y += 12.5
        y += 3
        h = min(260, max(190, 542-y))
        self.figure(self.d["figura_capa"], y, h)
        self.paragraph("<b>Resumo.</b> "+escape(self.d["resumo"]), y+h+14, self.body, raw=True)
        self.finish()

    def chapter(self, i, ch):
        ts = ch["timestamp"]
        self.begin("TIMESTAMP" if self.model else ts, None if self.model else video_time_url(self.d["video"], ts))
        self.line(M, 70, f"CAPÍTULO {i:02d}", "SansBold", 10, TEAL)
        y = self.paragraph(ch["titulo"], 88, self.title)+13
        h = min(304, max(220, 434-y))
        self.figure(ch["figura"],y,h)
        y = self.paragraph(ch["legenda"], y+h+10, self.caption)+16
        for p in ch["paragrafos"]:
            y = self.paragraph(p,y,self.body)+10
        self.finish()

    def errata(self):
        if not self.d.get("erratas"):
            return
        self.begin("ERRATAS")
        y = self.paragraph("Erratas e contextualizações", 68, self.title)+16
        for i,e in enumerate(self.d["erratas"],1):
            content = (f"<b>Correção {i:02d} — {escape(e['timestamp'] or 'timestamp não verificado')}</b><br/>"
                       f"<b>Trecho original:</b> {escape(e['trecho'])}<br/>"
                       f"<b>Informação corrigida:</b> {escape(e['correcao'])}<br/>"
                       f"<b>Fundamentação:</b> {escape(e['justificativa'])}")
            p=Paragraph(content,self.body)
            _, h=p.wrap(CW,H)
            if y+h>LIMIT:
                self.finish(); self.begin("ERRATAS"); y=68
            y=self.paragraph(content,y,self.body,raw=True)+16
        self.finish()

    def references(self):
        self.begin("REFERÊNCIAS")
        y = self.paragraph("Referências bibliográficas", 68, self.title)+10
        note = "Fontes numeradas por ordem de primeira aparição. Links clicáveis."
        if self.d["data_consulta"]:
            note += " Consulta em "+self.d["data_consulta"]+"."
        y=self.paragraph(note,y,self.caption)+18
        for i,r in enumerate(self.d["referencias"],1):
            url = r["url"]
            content = f"[{i}] {escape(r['descricao'])}<br/><link href={quoteattr(url)} color='#344E60'>{escape(url)}</link>"
            p=Paragraph(content,self.ref)
            _,h=p.wrap(CW,H)
            if y+h>LIMIT:
                self.finish(); self.begin("REFERÊNCIAS"); y=68
            y=self.paragraph(content,y,self.ref,raw=True)+10
        self.finish()

    def render(self):
        self.cover()
        for i,ch in enumerate(self.d["capitulos"],1):
            self.chapter(i,ch)
        self.errata()
        self.references()
        self.c.save()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("entrada",type=Path)
    ap.add_argument("saida",type=Path)
    ap.add_argument("--modelo",action="store_true")
    args=ap.parse_args()
    data=json.loads(args.entrada.read_text(encoding="utf-8"))
    validate(data,args.entrada.parent,args.modelo)
    register_fonts()
    args.saida.parent.mkdir(parents=True,exist_ok=True)
    temporary=args.saida.with_suffix(".tmp.pdf")
    try:
        Document(data,args.entrada.parent,temporary,args.modelo).render()
        temporary.replace(args.saida)
    finally:
        temporary.unlink(missing_ok=True)


if __name__=="__main__":
    main()
