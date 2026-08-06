# -*- coding: utf-8 -*-
"""
Generate ATS-friendly DOCX CV for António Manuel Francisco Marques.

Target: Costa Nova Industria — IT trainee with ERP/WMS/Shopify/Amazon integrations,
data-flow automation, internal apps, Power BI dashboards, SQL + Node.js
(oferta partilhada por ISCAREERS, 2026-06-16; candidatura preparada 2026-07-08).

Reuses the same visual system (palette, Calibri, layout) as the Controller /
Operations CVs so the family stays visually consistent across applications.

Honesty rules (do not invent):
- Mentions ONLY repos that are public on github.com/amfranciscomarques-dot.
- Node.js is framed as "from Next.js / REST API work" — not a standalone track record.
- No mention of "Grestel" (see README §3 — public version uses fictional Meridian Group).
- Power BI is framed as "Excel advanced + Power BI basics" — not yet a track record.

Run:  python3 generate_cv_costanova.py
"""

from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

# ---- palette (consistent with other CVs) -----------------------------------
ACCENT = RGBColor(0x1F, 0x4E, 0x79)
INK    = RGBColor(0x1A, 0x23, 0x32)
MUTED  = RGBColor(0x5A, 0x66, 0x75)
FONT   = "Calibri"


# ---- low-level helpers -----------------------------------------------------
def _set_run(run, *, size=None, bold=None, italic=None, color=None, font=FONT):
    run.font.name = font
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color
    return run


def _spacing(p, *, before=0, after=0, line=None):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if line is not None:
        pf.line_spacing = line
    return p


def _bottom_border(p, *, color="D8DEE6", size="6", space="2"):
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), size)
    bottom.set(qn("w:space"), space)
    bottom.set(qn("w:color"), color)
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_hyperlink(paragraph, url, text, *, size=9, color=MUTED, bold=False, underline=True):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")

    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), FONT)
    rFonts.set(qn("w:hAnsi"), FONT)
    rPr.append(rFonts)

    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    rPr.append(sz)
    if color is not None:
        col = OxmlElement("w:color")
        col.set(qn("w:val"), "{:02X}{:02X}{:02X}".format(color[0], color[1], color[2]))
        rPr.append(col)
    if bold:
        b = OxmlElement("w:b")
        rPr.append(b)
    if underline:
        u = OxmlElement("w:u")
        u.set(qn("w:val"), "single")
        rPr.append(u)
    new_run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    t.set(qn("xml:space"), "preserve")
    new_run.append(t)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def add_bullet(doc, text, *, size=10, color=INK):
    p = doc.add_paragraph(style="List Bullet")
    _spacing(p, before=0, after=2)
    r = p.add_run(text)
    _set_run(r, size=size, color=color)
    return p


def add_section_title(doc, text):
    p = doc.add_paragraph()
    _spacing(p, before=10, after=4)
    r = p.add_run(text.upper())
    _set_run(r, size=10.5, bold=True, color=ACCENT)
    _bottom_border(p)
    return p


def add_header(doc, name, role, contact_segments):
    p = doc.add_paragraph()
    _spacing(p, before=0, after=2)
    r = p.add_run(name)
    _set_run(r, size=24, bold=True, color=ACCENT)

    p = doc.add_paragraph()
    _spacing(p, before=0, after=4)
    r = p.add_run(role)
    _set_run(r, size=11.5, bold=True, color=INK)

    p = doc.add_paragraph()
    _spacing(p, before=0, after=0)
    for i, seg in enumerate(contact_segments):
        if i > 0:
            r = p.add_run("  |  ")
            _set_run(r, size=9, color=MUTED)
        if seg.get("url"):
            add_hyperlink(p, seg["url"], seg["text"], size=9, color=MUTED)
        else:
            r = p.add_run(seg["text"])
            _set_run(r, size=9, color=MUTED)

    # header bottom rule (accent)
    p_rule = doc.add_paragraph()
    _spacing(p_rule, before=2, after=6)
    pPr = p_rule._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "18")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "1F4E79")
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_summary(doc, text, *, size=10.5):
    p = doc.add_paragraph()
    _spacing(p, before=0, after=0, line=1.3)
    r = p.add_run(text)
    _set_run(r, size=size, color=INK)
    return p


def add_skills_block(doc, pairs):
    for label, value in pairs:
        p = doc.add_paragraph()
        _spacing(p, before=0, after=2, line=1.25)
        tab_stops = p.paragraph_format.tab_stops
        tab_stops.add_tab_stop(Cm(5.5))
        r = p.add_run(label)
        _set_run(r, size=10, bold=True, color=INK)
        r2 = p.add_run("\t" + value)
        _set_run(r2, size=10, color=MUTED)


def add_entry(doc, role, org, date, bullets, note=None):
    p = doc.add_paragraph()
    _spacing(p, before=4, after=1, line=1.2)
    r = p.add_run(role)
    _set_run(r, size=10.5, bold=True, color=INK)
    r2 = p.add_run(" · ")
    _set_run(r2, size=10.5, color=MUTED)
    r3 = p.add_run(org)
    _set_run(r3, size=10.5, color=MUTED)
    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Cm(16.0), alignment=WD_TAB_ALIGNMENT.RIGHT)
    r4 = p.add_run("\t" + date)
    _set_run(r4, size=9, color=MUTED)
    for b in bullets:
        add_bullet(doc, b)
    if note:
        p = doc.add_paragraph()
        _spacing(p, before=1, after=0)
        r = p.add_run(note)
        _set_run(r, size=9, italic=True, color=MUTED)


def add_project(doc, title, url, tag, bullets, stack):
    p = doc.add_paragraph()
    _spacing(p, before=6, after=1)
    r = p.add_run(title)
    _set_run(r, size=10.8, bold=True, color=INK)
    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Cm(16.0), alignment=WD_TAB_ALIGNMENT.RIGHT)
    r_tab = p.add_run("\t")
    _set_run(r_tab, size=10.8)
    add_hyperlink(p, url, url.replace("https://", ""), size=8.8, color=ACCENT)
    if tag:
        p = doc.add_paragraph()
        _spacing(p, before=0, after=2)
        r = p.add_run(tag)
        _set_run(r, size=9, italic=True, color=MUTED)
    for b in bullets:
        add_bullet(doc, b)
    p = doc.add_paragraph()
    _spacing(p, before=2, after=4)
    r = p.add_run(stack)
    _set_run(r, size=8.8, color=MUTED)


def add_note(doc, text):
    p = doc.add_paragraph()
    _spacing(p, before=2, after=0)
    r = p.add_run(text)
    _set_run(r, size=9, italic=True, color=MUTED)


def configure_page(doc):
    for section in doc.sections:
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(1.8)
        section.right_margin = Cm(1.8)


# ---- content ---------------------------------------------------------------
NAME = "António Manuel Francisco Marques"
ROLE = "IT · Integração de Sistemas · Dados · Finanças + Programação"

CONTACT = [
    {"text": "amfranciscomarques@gmail.com", "url": "mailto:amfranciscomarques@gmail.com"},
    {"text": "+351 914 203 997"},
    {"text": "Aveiro, Portugal"},
    {"text": "linkedin.com/in/antoniomfm", "url": "https://www.linkedin.com/in/antoniomfm"},
    {"text": "github.com/amfranciscomarques-dot", "url": "https://github.com/amfranciscomarques-dot"},
]

SUMMARY = (
    "Finalista de Finanças (ISCA-UA, conclusão prevista janeiro de 2027) com três anos em ambiente industrial "
    "(Polinter · Grupo Polisport — robótica, qualidade para clientes automóveis, reporte de KPIs de produção) "
    "e base em programação e sistemas vinda da transição curricular de Engenharia Eletrotécnica e de Sistemas (UA). "
    "No GitHub mantenho um motor de consolidação financeira full-stack (Next.js/TypeScript/Prisma) e um toolkit "
    "quantitativo em Python — trabalho onde a peça técnica nunca está desligada do problema de negócio que "
    "estou a tentar resolver. Procuro exatamente o que esta função descreve: trabalhar com produção, logística "
    "e comercial, traduzir o que falta em soluções de integração e dados, e construir aplicações internas que "
    "realmente sirvam quem as vai usar."
)

SKILLS = [
    ("Linguagens & Dados",
     "SQL / SQLite (queries, joins, modelação relacional) · Python (pandas, numpy, scripting) · "
     "TypeScript · JavaScript · Node.js (a partir do trabalho com Next.js e APIs REST)"),
    ("Integração & Automação",
     "REST APIs e webhooks · ETL e pipelines de dados · JSON / CSV · "
     "versionamento com Git · noções de CI (GitHub Actions)"),
    ("Análise & Reporting",
     "Excel avançado (Power Query, modelos, tabelas dinâmicas) · Power BI (básico) · "
     "SQL para reporting e reconciliação · noções de DAX"),
    ("Plataformas & Conceitos",
     "ERP (SAP / Microsoft Dynamics — conceitos) · WMS, PIM/DAM, PLM (conceitos) · "
     "e-commerce (Shopify, Amazon Seller Central — conceitos) · noções de redes e infraestrutura"),
    ("Negócio Industrial",
     "3 anos em chão de fábrica (produção, qualidade, OEE, stocks) · tradução entre linguagem técnica e operacional · "
     "causa-raiz, melhoria contínua, KPIs"),
    ("Idiomas",
     "Português (nativo) · Inglês (C1, técnico)"),
    ("Transversais",
     "Autonomia · rigor analítico · facilidade em comunicar com pessoas de áreas distintas · responsabilidade"),
]

PROJECTS = [
    {
        "title": "Motor de Consolidação Financeira — finance-global-model",
        "url": "https://github.com/amfranciscomarques-dot/finance-global-model",
        "tag": "Aplicação full-stack com base de dados relacional, APIs REST e dashboards de reporting",
        "bullets": [
            "Schema relacional (Prisma/SQLite) para balancetes, demonstrações por entidade, eliminações intragrupo, IAS 21 e cadeia fiscal PT — modelação de dados empresarial ponta a ponta.",
            "APIs REST (route handlers em Next.js/Node.js) expõem o motor de cálculo: integração entre persistência, regras fiscais e camada de reporting — o mesmo padrão de arquitetura que uma integração ERP↔WMS exige.",
            "Dashboards de gestão que partilham dados consolidados com várias equipas, com validação automática (testes golden-value) que deteta qualquer desvio ao cêntimo.",
            "Validado contra dados reais de um grupo industrial; versão pública usa empresa fictícia (Meridian Group) por razões de confidencialidade.",
        ],
        "stack": "Next.js · TypeScript · Node.js · Prisma / SQLite · funções puras testadas",
    },
    {
        "title": "Toolkit Quantitativo FX — cross-rates",
        "url": "https://github.com/amfranciscomarques-dot/cross-rates",
        "tag": "Biblioteca Python rigorosa de cross-rates, forwards e deteção de arbitragem",
        "bullets": [
            "Precisão decimal (`Decimal`), 100% type-checked (`mypy --strict`) e testado contra exercícios resolvidos da literatura (Madura, Shapiro, Eun & Resnick).",
            "Mesmo rigor de validação que se aplica a um pipeline de dados de produção: regras claras, casos de teste, sem atalhos.",
        ],
        "stack": "Python · Decimal · pytest · mypy --strict",
    },
    {
        "title": "Simulador Monte Carlo — world-cup-sim",
        "url": "https://github.com/amfranciscomarques-dot/world-cup-sim",
        "tag": "Pipeline de simulação estatística com modelo de Poisson e integração de odds externas",
        "bullets": [
            "Ingestão de dados via API, transformação com pandas/numpy, e persistência em SQLite — padrão reutilizável para qualquer projeto de automatização de fluxos de dados.",
        ],
        "stack": "Python · pandas · numpy · SQLite · APIs externas",
    },
]

EXPERIENCE = [
    {
        "role": "Técnico de Robótica e Operações Industriais",
        "org": "Polinter · Grupo Polisport",
        "date": "2024 – 2025",
        "bullets": [
            "Operação e programação básica de células robotizadas em linha de produção; diagnóstico e resolução de paragens.",
            "Reporte de dados de produção (OEE, taxas de defeito, tempos de ciclo) — dados que saíam da fábrica alimentavam decisões de gestão.",
            "Ponte entre equipas técnicas, comerciais e gestão; foco em proteger margens operacionais.",
        ],
    },
    {
        "role": "Operador de Controlo de Qualidade",
        "org": "Polinter · Grupo Polisport",
        "date": "2022 – 2024",
        "bullets": [
            "Auditorias de qualidade para clientes automóveis (KTM, Husqvarna, GASGAS); análise de causa-raiz de defeitos e planos de ação corretiva.",
            "Identificação de padrões de defeito e contribuição para a redução de desperdício de material.",
            "Reporting de dados de produção para a equipa de melhoria contínua.",
        ],
    },
]

EDUCATION = [
    {
        "role": "Licenciatura em Finanças (Pós-Laboral)",
        "org": "ISCA – Universidade de Aveiro",
        "date": "2022 – 2027",
        "note": "Foco em análise financeira, contabilidade de custos e fiscalidade. Conclusão prevista: janeiro de 2027.",
    },
    {
        "role": "Licenciatura (não concluída) em Engenharia Eletrotécnica e de Sistemas",
        "org": "Universidade de Aveiro",
        "date": "2014 – 2017",
        "note": "Três anos de formação em programação, eletrónica e sistemas — origem da base técnica (SQL, scripting, lógica de sistemas) que mantenho viva nos projetos GitHub.",
    },
    {
        "role": "12.º Ano — Ciências e Tecnologias",
        "org": "Agr. de Escolas do Búzio, Vale de Cambra",
        "date": "2013 – 2014",
        "note": "Média final: 15 valores (Inglês 17, Física 17).",
    },
]

ADDITIONAL = [
    "Carta de condução Categoria B (viatura própria) — disponível para deslocações em Vagos/Aveiro.",
    "Disponibilidade: imediata, em regime a combinar com o programa de estágios ISCAREERS.",
    "Portfólio técnico completo: github.com/amfranciscomarques-dot",
]


def build(doc):
    configure_page(doc)
    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(10.5)
    style.font.color.rgb = INK

    add_header(doc, NAME, ROLE, CONTACT)

    add_section_title(doc, "Perfil")
    add_summary(doc, SUMMARY)

    add_section_title(doc, "Competências Técnicas")
    add_skills_block(doc, SKILLS)

    add_section_title(doc, "Projetos com Relevância para a Função")
    for proj in PROJECTS:
        add_project(doc, proj["title"], proj["url"], proj["tag"], proj["bullets"], proj["stack"])

    add_section_title(doc, "Experiência Profissional")
    for e in EXPERIENCE:
        add_entry(doc, e["role"], e["org"], e["date"], e["bullets"])

    add_section_title(doc, "Educação")
    for e in EDUCATION:
        add_entry(doc, e["role"], e["org"], e["date"], [], note=e["note"])

    add_section_title(doc, "Outras Informações")
    for a in ADDITIONAL:
        add_bullet(doc, a)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    doc = Document()
    build(doc)
    out = os.path.join(here, "CV_Antonio_Marques_CostaNova.docx")
    doc.save(out)
    print("wrote", out)