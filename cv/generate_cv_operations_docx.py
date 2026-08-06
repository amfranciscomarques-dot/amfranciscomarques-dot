# -*- coding: utf-8 -*-
"""
Generate ATS-friendly DOCX CVs for Antonio Manuel Francisco Marques — Operations track.

Mirrors the approved consolidated HTML CVs (Operations, Data & Financial Analysis focus).
Produces:
  - CV_Antonio_Marques_Operations_PT.docx
  - CV_Antonio_Marques_Operations_EN.docx

Run:  py -3.12 generate_cv_operations_docx.py
"""

from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---- palette (mirrors HTML CVs) ---------------------------------------------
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


def _bottom_border(p):
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), "D8DEE6")
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_hyperlink(paragraph, url, text, *, size=9, color=MUTED, bold=False):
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


def add_header(doc, name, role, contact_segments):
    # Name
    p = doc.add_paragraph()
    _spacing(p, before=0, after=2)
    r = p.add_run(name)
    _set_run(r, size=24, bold=True, color=ACCENT)
    # Role
    p = doc.add_paragraph()
    _spacing(p, before=0, after=4)
    r = p.add_run(role)
    _set_run(r, size=11.5, bold=True, color=INK)
    # Contact (single line, mixed plain runs + hyperlinks)
    p = doc.add_paragraph()
    _spacing(p, before=0, after=0)
    for i, seg in enumerate(contact_segments):
        if i > 0:
            r = p.add_run(" | ")
            _set_run(r, size=9, color=MUTED)
        if seg.get("url"):
            add_hyperlink(p, seg["url"], seg["text"], size=9, color=MUTED)
        else:
            r = p.add_run(seg["text"])
            _set_run(r, size=9, color=MUTED)
    # Header bottom rule (thick accent)
    p_rule = doc.add_paragraph()
    _spacing(p_rule, before=2, after=6)
    pPr = p_rule._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "18")  # ~2.25pt
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "1F4E79")
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_section_title(doc, text):
    p = doc.add_paragraph()
    _spacing(p, before=10, after=4)
    r = p.add_run(text.upper())
    _set_run(r, size=10.5, bold=True, color=ACCENT)
    _bottom_border(p)
    return p


def add_summary(doc, text, *, size=10.5):
    p = doc.add_paragraph()
    _spacing(p, before=0, after=0, line=1.3)
    r = p.add_run(text)
    _set_run(r, size=size, color=INK)
    return p


def add_skills_block(doc, pairs):
    """pairs: list of (label, value). Two-column grid via tab stops."""
    for label, value in pairs:
        p = doc.add_paragraph()
        _spacing(p, before=0, after=2, line=1.25)
        # Use a right-aligned tab at ~4.5cm so the label column lines up
        tab_stops = p.paragraph_format.tab_stops
        tab_stops.add_tab_stop(Cm(4.5), alignment=2)  # 2 = CENTER? we use a number; safer: use WD_TAB_ALIGNMENT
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
    # Date on the right via tab
    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Cm(16.0), alignment=1)  # right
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
    _spacing(p, before=4, after=1)
    r = p.add_run(title)
    _set_run(r, size=10.8, bold=True, color=INK)
    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Cm(16.0), alignment=1)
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


# ---- content (mirrors HTML) ------------------------------------------------
NAME = "António Manuel Francisco Marques"
ROLE_PT = "Operações · Dados e Análise Financeira · Finanças + Python"
ROLE_EN = "Operations · Data & Financial Analysis · Finance + Python"

CONTACT_PT = [
    {"text": "amfranciscomarques@gmail.com", "url": "mailto:amfranciscomarques@gmail.com"},
    {"text": "+351 914 203 997"},
    {"text": "Aveiro, Portugal"},
    {"text": "linkedin.com/in/antoniomfm", "url": "https://linkedin.com/in/antoniomfm"},
    {"text": "github.com/amfranciscomarques-dot", "url": "https://github.com/amfranciscomarques-dot"},
]
CONTACT_EN = CONTACT_PT

SUMMARY_PT = (
    "Finalista de Finanças (ISCA-UA, conclusão prevista janeiro de 2027) com base operacional-industrial e de "
    "dados adquirida em ambiente produtivo. Em Polinter · Grupo Polisport trabalhei em linha de produção, "
    "auditorias de qualidade para clientes automóveis (KTM, Husqvarna, GASGAS), reporte de dados de produção e "
    "redução de desperdício — onde a leitura de números, causas-raiz e otimização de processos foram parte do "
    "dia a dia. Complemento com análise financeira, modelação em Excel/Power BI e Python (pandas, SQL). "
    "Procuro uma função em análise de operações, business/data analytics, planeamento ou finanças com forte "
    "componente de dados, em ambiente industrial, retalho, serviços ou consultoria — remoto, híbrido ou presencial."
)

SUMMARY_EN = (
    "Final-year Finance student (ISCA-University of Aveiro, completion expected January 2027) with a hands-on "
    "operations and data background built on the factory floor. At Polinter · Polisport Group I worked with "
    "production lines, robotic cells, quality audits for automotive clients (KTM, Husqvarna, GASGAS) and the "
    "data reporting used to drive optimisation and cost control — where reading numbers, root-cause analysis and "
    "process improvement were part of the daily routine. I complement that with financial analysis, Excel/Power BI "
    "modelling and Python (pandas, SQL). Open to roles in operations analysis, business/data analytics, planning "
    "or finance with strong data exposure — in industry, retail, services or consulting — remote, hybrid or on-site."
)

SKILLS_PT = [
    ("Dados e Ferramentas", "Excel avançado (tabelas dinâmicas, Power Query, modelos) · Power BI · Python (pandas, numpy) · SQL / SQLite · PowerPoint"),
    ("Operações e Qualidade", "Análise de processos · auditorias de qualidade · análise de causas-raiz (5 Whys, Ishikawa) · reporte de KPIs de produção · redução de desperdício · normas de cliente (automóvel)"),
    ("Finanças e Análise", "Contabilidade de custos · orçamentação · análise custo-benefício · NPV / IRR · fiscalidade empresarial PT (IRC noções) · reporting financeiro"),
    ("Desenvolvimento", "Python · Git · testes automatizados (pytest) · noções de IA aplicada · familiaridade com SAP/MDynamics (em aprendizagem)"),
    ("Idiomas", "Português (nativo) · Inglês (C1)"),
    ("Transversais", "Autonomia · rigor analítico · resiliência sob pressão · orientação para a eficiência · trabalho em equipa em chão de fábrica"),
]
SKILLS_EN = [
    ("Data & Tools", "Advanced Excel (pivot tables, Power Query, modelling) · Power BI · Python (pandas, numpy) · SQL / SQLite · PowerPoint"),
    ("Operations & Quality", "Process analysis · quality audits · root-cause analysis (5 Whys, Ishikawa) · production KPI reporting · waste reduction · automotive customer standards"),
    ("Finance & Analysis", "Cost accounting · budgeting · cost-benefit analysis · NPV / IRR · Portuguese corporate tax (IRC basics) · financial reporting"),
    ("Development", "Python · Git · automated testing (pytest) · applied AI basics · familiarity with SAP/MDynamics (learning)"),
    ("Languages", "Portuguese (native) · English (C1)"),
    ("Soft skills", "Autonomy · analytical rigour · resilience under pressure · efficiency orientation · team work on the shop floor"),
]

EXPERIENCE_PT = [
    {
        "role": "Técnico de Robótica e Operações Industriais",
        "org": "Polinter · Grupo Polisport",
        "date": "2024 – 2025",
        "bullets": [
            "Operação e programação básica de células robotizadas em linha de produção; diagnóstico e resolução de paragens.",
            "Reporte de dados de produção (OEE, taxas de defeito, tempos de ciclo) usados em otimização e controlo de custos.",
            "Ponte entre equipas técnicas e gestão de produção; foco em proteger margens operacionais.",
        ],
    },
    {
        "role": "Operador de Controlo de Qualidade",
        "org": "Polinter · Grupo Polisport",
        "date": "2022 – 2024",
        "bullets": [
            "Auditorias de qualidade para clientes automóveis (KTM, Husqvarna, GASGAS); análise de causas-raiz de defeitos.",
            "Identificação de padrões de defeito e contribuição para a redução de desperdício de material.",
            "Reporting de dados de produção usados em otimização contínua e controlo de custos.",
        ],
    },
    {
        "role": "Staff de Restauração (Outsourcing)",
        "org": "OXALÁ",
        "date": "2018 – 2022",
        "bullets": [
            "Atendimento e gestão de pedidos em ambiente de alta pressão; coordenação de equipa e resiliência ao stress.",
        ],
    },
]
EXPERIENCE_EN = [
    {
        "role": "Robotics & Industrial Operations Technician",
        "org": "Polinter · Polisport Group",
        "date": "2024 – 2025",
        "bullets": [
            "Operation and basic programming of robotic cells on the production line; diagnosing and resolving downtime events.",
            "Production data reporting (OEE, defect rates, cycle times) feeding optimisation and cost control.",
            "Bridge between technical teams and production management; focus on protecting operational margins.",
        ],
    },
    {
        "role": "Quality Control Operator",
        "org": "Polinter · Polisport Group",
        "date": "2022 – 2024",
        "bullets": [
            "Quality audits for automotive clients (KTM, Husqvarna, GASGAS); root-cause analysis of defects.",
            "Pattern identification in defect data, contributing to material waste reduction.",
            "Production data reporting feeding continuous improvement and cost control.",
        ],
    },
    {
        "role": "Restaurant Staff (Outsourcing)",
        "org": "OXALÁ",
        "date": "2018 – 2022",
        "bullets": [
            "Service and order management under high pressure; team coordination and stress resilience.",
        ],
    },
]

EDU_PT = [
    {
        "role": "Licenciatura em Finanças",
        "sub": "(Pós-Laboral) · ISCA – Universidade de Aveiro",
        "date": "2022 – 2027",
        "note": "Foco em contabilidade de custos, análise financeira, fiscalidade e métodos quantitativos. Trabalhador-estudante autofinanciado. Transição consciente de Eng.ª Eletrónica e de Sistemas (UA) para Finanças. Conclusão prevista: janeiro de 2027.",
    },
    {
        "role": "12.º Ano — Ciências e Tecnologias",
        "sub": "Agr. de Escolas do Búzio, Vale de Cambra",
        "date": "2013 – 2014",
        "note": "Média final: 15 valores (Inglês 17, Física 17).",
    },
]
EDU_EN = [
    {
        "role": "BSc in Finance",
        "sub": "(Evening programme) · ISCA – University of Aveiro",
        "date": "2022 – 2027",
        "note": "Focus on cost accounting, financial analysis, taxation and quantitative methods. Self-funded working student. Conscious transition from Electronic and Systems Engineering (UA) to Finance. Expected completion: January 2027.",
    },
    {
        "role": "12th Grade — Sciences and Technologies",
        "sub": "Agr. de Escolas do Búzio, Vale de Cambra",
        "date": "2013 – 2014",
        "note": "Final average: 15/20 (English 17, Physics 17).",
    },
]

PROJECT_PT = {
    "title": "Modelo de Consolidação Financeira Multi-entidade",
    "url": "https://github.com/amfranciscomarques-dot/finance-global-model",
    "tag": "Aplicação full-stack de consolidação e reporting de grupo",
    "bullets": [
        "Motor de consolidação: balancetes → demonstrações por entidade → eliminações intragrupo → demonstrações consolidadas.",
        "Cadeia fiscal portuguesa real (IRC, derrama, tributação autónoma) e avaliação de investimentos (NPV, IRR).",
        "Reporting visual (dashboard) com regras de validação e reconciliação automática.",
    ],
    "stack": "Next.js · TypeScript · Prisma / SQLite · funções financeiras puras testadas",
}
PROJECT_EN = {
    "title": "Multi-Entity Financial Consolidation Model",
    "url": "https://github.com/amfranciscomarques-dot/finance-global-model",
    "tag": "Full-stack consolidation and group reporting application",
    "bullets": [
        "Consolidation engine: trial balances → per-entity statements → intercompany eliminations → consolidated statements.",
        "Portuguese corporate tax chain (IRC, surcharges, autonomous taxation) and investment appraisal (NPV, IRR).",
        "Visual dashboard reporting with validation rules and automatic reconciliation.",
    ],
    "stack": "Next.js · TypeScript · Prisma / SQLite · tested pure financial functions",
}


# ---- builders --------------------------------------------------------------
def build_pt():
    doc = Document()
    configure_page(doc)
    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(10.5)
    style.font.color.rgb = INK

    add_header(doc, NAME, ROLE_PT, CONTACT_PT)

    add_section_title(doc, "Perfil")
    add_summary(doc, SUMMARY_PT)

    add_section_title(doc, "Competências")
    add_skills_block(doc, SKILLS_PT)

    add_section_title(doc, "Experiência Profissional")
    for e in EXPERIENCE_PT:
        add_entry(doc, e["role"], e["org"], e["date"], e["bullets"])

    add_section_title(doc, "Projetos em Destaque")
    add_project(doc, PROJECT_PT["title"], PROJECT_PT["url"], PROJECT_PT["tag"], PROJECT_PT["bullets"], PROJECT_PT["stack"])
    add_note(doc, "Outros projetos (FX quant, pricing de opções, fixed income/ALM, simulações Monte Carlo) disponíveis no GitHub.")

    add_section_title(doc, "Educação")
    for e in EDU_PT:
        add_entry(doc, e["role"], e["sub"], e["date"], [], note=e["note"])

    add_section_title(doc, "Outras Informações")
    add_bullet(doc, "Carta de condução Categoria B (viatura própria).")
    add_bullet(doc, "Disponibilidade: remoto, híbrido ou presencial; geograficamente móvel.")
    add_bullet(doc, "Portfólio técnico: github.com/amfranciscomarques-dot")

    return doc


def build_en():
    doc = Document()
    configure_page(doc)
    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(10.5)
    style.font.color.rgb = INK

    add_header(doc, NAME, ROLE_EN, CONTACT_EN)

    add_section_title(doc, "Profile")
    add_summary(doc, SUMMARY_EN)

    add_section_title(doc, "Skills")
    add_skills_block(doc, SKILLS_EN)

    add_section_title(doc, "Professional Experience")
    for e in EXPERIENCE_EN:
        add_entry(doc, e["role"], e["org"], e["date"], e["bullets"])

    add_section_title(doc, "Selected Projects")
    add_project(doc, PROJECT_EN["title"], PROJECT_EN["url"], PROJECT_EN["tag"], PROJECT_EN["bullets"], PROJECT_EN["stack"])
    add_note(doc, "Other projects (FX quant, option pricing, fixed income/ALM, Monte Carlo simulations) available on GitHub.")

    add_section_title(doc, "Education")
    for e in EDU_EN:
        add_entry(doc, e["role"], e["sub"], e["date"], [], note=e["note"])

    add_section_title(doc, "Other Information")
    add_bullet(doc, "Driving licence Category B (own vehicle).")
    add_bullet(doc, "Availability: remote, hybrid or on-site; geographically mobile.")
    add_bullet(doc, "Technical portfolio: github.com/amfranciscomarques-dot")

    return doc


if __name__ == "__main__":
    pt = build_pt()
    pt.save("CV_Antonio_Marques_Operations_PT.docx")
    print("OK CV_Antonio_Marques_Operations_PT.docx")

    en = build_en()
    en.save("CV_Antonio_Marques_Operations_EN.docx")
    print("OK CV_Antonio_Marques_Operations_EN.docx")