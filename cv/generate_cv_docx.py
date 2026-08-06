# -*- coding: utf-8 -*-
"""
Generate ATS-friendly DOCX CVs for Antonio Manuel Francisco Marques.

Mirrors the approved consolidated HTML CVs (Controller / FP&A focus, 2026-06-20).
Produces:
  - CV_Antonio_Marques_Controller_PT.docx
  - CV_Antonio_Marques_Controller_EN.docx

Run:  py -3.12 generate_cv_docx.py
"""

from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---- palette ---------------------------------------------------------------
ACCENT = RGBColor(0x1F, 0x4E, 0x79)   # navy
INK    = RGBColor(0x1A, 0x23, 0x32)   # near-black
MUTED  = RGBColor(0x5A, 0x66, 0x75)   # grey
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
    """Add a thin bottom rule to a paragraph (used for section headings)."""
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")        # 0.75pt
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), "D8DEE6")
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_hyperlink(paragraph, url, text, *, size=9, color=MUTED, underline=False):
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

    c = OxmlElement("w:color")
    c.set(qn("w:val"), "%02X%02X%02X" % (color[0], color[1], color[2]))
    rPr.append(c)

    if underline:
        u = OxmlElement("w:u")
        u.set(qn("w:val"), "single")
        rPr.append(u)

    new_run.append(rPr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    new_run.append(t)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)
    return hyperlink


# ---- block builders --------------------------------------------------------
def heading(doc, text):
    p = doc.add_paragraph()
    _spacing(p, before=11, after=5, line=1.0)
    r = p.add_run(text.upper())
    _set_run(r, size=10.5, bold=True, color=ACCENT)
    r.font.element.rPr.append(_spacing_chars(60))  # letter spacing
    _bottom_border(p)
    return p


def _spacing_chars(twips):
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:val"), str(twips))
    return spacing


def bullet(doc, text, *, size=10.3, color=INK, indent=0.0):
    p = doc.add_paragraph()
    _spacing(p, before=0, after=2, line=1.12)
    pf = p.paragraph_format
    pf.left_indent = Cm(0.5 + indent)
    pf.first_line_indent = Cm(-0.35)
    rb = p.add_run("▸  ")          # ▸
    _set_run(rb, size=8, color=ACCENT)
    r = p.add_run(text)
    _set_run(r, size=size, color=color)
    return p


def right_tab(doc, p):
    """Configure a single right-aligned tab stop at the content right edge."""
    section = doc.sections[0]
    width = section.page_width - section.left_margin - section.right_margin
    p.paragraph_format.tab_stops.add_tab_stop(width, WD_TAB_ALIGNMENT.RIGHT)


# ---- content model ---------------------------------------------------------
def build(doc, c):
    # margins / page
    s = doc.sections[0]
    s.page_height = Cm(29.7)
    s.page_width = Cm(21.0)
    s.top_margin = Cm(1.4)
    s.bottom_margin = Cm(1.4)
    s.left_margin = Cm(1.7)
    s.right_margin = Cm(1.7)

    # default style
    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(10.3)
    normal.font.color.rgb = INK
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.line_spacing = 1.12

    # ---- header: name ----
    p = doc.add_paragraph()
    _spacing(p, before=0, after=1, line=1.0)
    r = p.add_run(c["name"])
    _set_run(r, size=23, bold=True, color=ACCENT)

    # role
    p = doc.add_paragraph()
    _spacing(p, before=0, after=3, line=1.0)
    r = p.add_run(c["role"])
    _set_run(r, size=11, bold=True, color=INK)

    # contact (single line, with links)
    p = doc.add_paragraph()
    _spacing(p, before=0, after=2, line=1.0)
    add_hyperlink(p, "mailto:" + c["email"], c["email"], size=9, color=MUTED)
    _set_run(p.add_run("   |   "), size=9, color=RGBColor(0xC0, 0xC8, 0xD0))
    _set_run(p.add_run(c["phone"]), size=9, color=MUTED)
    _set_run(p.add_run("   |   "), size=9, color=RGBColor(0xC0, 0xC8, 0xD0))
    _set_run(p.add_run(c["location"]), size=9, color=MUTED)
    _set_run(p.add_run("   |   "), size=9, color=RGBColor(0xC0, 0xC8, 0xD0))
    add_hyperlink(p, "https://" + c["linkedin"], c["linkedin"], size=9, color=MUTED)
    _set_run(p.add_run("   |   "), size=9, color=RGBColor(0xC0, 0xC8, 0xD0))
    add_hyperlink(p, "https://" + c["github"], c["github"], size=9, color=MUTED)

    # rule under header
    rule = doc.add_paragraph()
    _spacing(rule, before=2, after=0, line=1.0)
    pPr = rule._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "18")  # ~2.25pt
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "1F4E79")
    pBdr.append(bottom)
    pPr.append(pBdr)

    # ---- profile ----
    heading(doc, c["t_profile"])
    p = doc.add_paragraph()
    _spacing(p, before=2, after=0, line=1.18)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    _set_run(p.add_run(c["summary"]), size=10.3, color=INK)

    # ---- skills ----
    heading(doc, c["t_skills"])
    for label, value in c["skills"]:
        p = doc.add_paragraph()
        _spacing(p, before=1, after=1, line=1.12)
        p.paragraph_format.left_indent = Cm(0.0)
        rl = p.add_run(label + ":  ")
        _set_run(rl, size=10.3, bold=True, color=INK)
        rv = p.add_run(value)
        _set_run(rv, size=10.3, color=MUTED)

    # ---- projects ----
    heading(doc, c["t_projects"])
    for proj in c["projects"]:
        p = doc.add_paragraph()
        _spacing(p, before=4, after=0, line=1.05)
        right_tab(doc, p)
        rt = p.add_run(proj["title"])
        _set_run(rt, size=10.8, bold=True, color=INK)
        p.add_run("\t")
        add_hyperlink(p, "https://" + proj["url"], proj["url_label"], size=8.6, color=ACCENT)

        pt = doc.add_paragraph()
        _spacing(pt, before=1, after=2, line=1.0)
        _set_run(pt.add_run(proj["tag"]), size=9, italic=True, color=MUTED)

        for b in proj["bullets"]:
            bullet(doc, b, size=10.0)

        ps = doc.add_paragraph()
        _spacing(ps, before=2, after=0, line=1.0)
        ps.paragraph_format.left_indent = Cm(0.5)
        _set_run(ps.add_run(c["t_stack"] + ": "), size=8.8, bold=True, color=MUTED)
        _set_run(ps.add_run(proj["stack"]), size=8.8, color=MUTED)

    pn = doc.add_paragraph()
    _spacing(pn, before=4, after=0, line=1.0)
    _set_run(pn.add_run(c["projects_note"]), size=9, italic=True, color=MUTED)

    # ---- experience ----
    heading(doc, c["t_experience"])
    for e in c["experience"]:
        p = doc.add_paragraph()
        _spacing(p, before=4, after=1, line=1.05)
        right_tab(doc, p)
        _set_run(p.add_run(e["role"]), size=10.3, bold=True, color=INK)
        _set_run(p.add_run("  ·  " + e["org"]), size=10.3, color=MUTED)
        p.add_run("\t")
        _set_run(p.add_run(e["date"]), size=9, color=MUTED)
        for b in e["bullets"]:
            bullet(doc, b, size=10.0)

    # ---- education ----
    heading(doc, c["t_education"])
    for e in c["education"]:
        p = doc.add_paragraph()
        _spacing(p, before=4, after=1, line=1.05)
        right_tab(doc, p)
        _set_run(p.add_run(e["role"]), size=10.3, bold=True, color=INK)
        _set_run(p.add_run("  ·  " + e["org"]), size=10.3, color=MUTED)
        p.add_run("\t")
        _set_run(p.add_run(e["date"]), size=9, color=MUTED)
        pn2 = doc.add_paragraph()
        _spacing(pn2, before=0, after=0, line=1.1)
        pn2.paragraph_format.left_indent = Cm(0.0)
        _set_run(pn2.add_run(e["note"]), size=9, color=MUTED)

    # ---- additional ----
    heading(doc, c["t_additional"])
    for b in c["additional"]:
        bullet(doc, b, size=10.0)

    return doc


# ---- data ------------------------------------------------------------------
COMMON = {
    "name": "António Manuel Francisco Marques",
    "email": "amfranciscomarques@gmail.com",
    "phone": "+351 914 203 997",
    "linkedin": "linkedin.com/in/antoniomfm",
    "github": "github.com/amfranciscomarques-dot",
}

EN = dict(COMMON,
    role="Controlling & FP&A  ·  Financial Analysis  ·  Finance + Python",
    location="Aveiro, Portugal",
    t_profile="Profile",
    t_skills="Skills",
    t_projects="Selected Projects",
    t_stack="Stack",
    t_experience="Professional Experience",
    t_education="Education",
    t_additional="Additional Information",
    summary=(
        "Final-year Finance student (ISCA-UA) focused on management control and FP&A, with a "
        "rare edge: on top of the finance grounding, I build my own tools. I developed a "
        "multi-entity financial consolidation model that applies the real Portuguese tax rules "
        "(corporate income tax, municipal/state surtax, autonomous taxation) and runs investment "
        "appraisal (NPV/IRR), validated against the real financial statements of a corporate group. "
        "A working student for several years, so high autonomy, analytical and systems thinking, and "
        "an eye for detail carried over from industrial quality control. I am looking for a role in "
        "management control / financial analysis, ideally remote or hybrid."
    ),
    skills=[
        ("Finance & Controlling",
         "Management control · multi-entity consolidation · financial analysis · cost accounting "
         "· budgeting · cost-benefit analysis · NPV / IRR · Portuguese corporate tax (IRC) · reporting"),
        ("Tools & Data",
         "Advanced Excel (pivot tables, modeling) · Power BI · Python (pandas, numpy) · SQL / SQLite"),
        ("Development",
         "FastAPI · Next.js / TypeScript · Git · automated testing (pytest) · applied AI fundamentals "
         "(agentic workflows / LLM)"),
        ("Languages", "Portuguese (native) · English (C1, CEFR)"),
        ("Core strengths", "Autonomy · analytical rigor · resilience under pressure · efficiency-driven"),
    ],
    projects=[
        {
            "title": "Multi-entity Financial Consolidation Model",
            "url": "github.com/amfranciscomarques-dot/finance-global-model",
            "url_label": "github.com/.../finance-global-model",
            "tag": "Full-stack group consolidation and reporting application",
            "bullets": [
                "Consolidation engine: trial balances → entity-level statements → intragroup eliminations → consolidated group statements.",
                "Real Portuguese tax chain: corporate income tax (IRC), municipal/state surtax, autonomous taxation and incentives (SIFIDE/RFAI).",
                "Investment appraisal (NPV, IRR, discounted payback) and currency translation at closing rates (ECB convention).",
                "Validated against the real financial statements of a corporate group (2024 figures), with reconciliation tests.",
            ],
            "stack": "Next.js · TypeScript · Prisma / SQLite · tested pure financial functions",
        },
        {
            "title": "FX Math & Arbitrage Toolkit",
            "url": "github.com/amfranciscomarques-dot/cross-rates",
            "url_label": "github.com/.../cross-rates",
            "tag": "Quantitative FX library validated against academic textbooks",
            "bullets": [
                "Cross-rates with full bid/ask microstructure and covered-interest-parity (CIP) forwards with day-count conventions (Act/360, Act/365).",
                "Triangular and geographic arbitrage detection as cycles in a currency graph; forward vs money-market hedging analysis.",
                "Decimal-precision financial core, 100% type-checked (mypy --strict) and tested against worked exercises from Madura, Shapiro and Eun & Resnick.",
            ],
            "stack": "Python · Decimal · pytest · mypy --strict",
        },
    ],
    projects_note="Other projects (options pricing, fixed income / ALM, statistical arbitrage, AI workflows) available on GitHub.",
    experience=[
        {
            "role": "Robotics & Industrial Operations Technician",
            "org": "Polinter · Polisport Group",
            "date": "2024 – 2025",
            "bullets": [
                "Optimized production processes to cut failures and downtime, protecting operating margins.",
                "Diagnosed and resolved technical issues on the production line; a bridge between technical teams and management.",
            ],
        },
        {
            "role": "Quality Control Operator",
            "org": "Polinter · Polisport Group",
            "date": "2022 – 2024",
            "bullets": [
                "Quality audits for automotive clients (KTM, Husqvarna, GASGAS); root-cause analysis of defects.",
                "Reduced material waste and reported production data used for optimization and cost control.",
            ],
        },
        {
            "role": "Hospitality Staff (Outsourcing)",
            "org": "OXALÁ",
            "date": "2018 – 2022",
            "bullets": [
                "Service and order management in a high-pressure environment; team coordination and resilience under stress.",
            ],
        },
    ],
    education=[
        {
            "role": "BSc in Finance (Evening Programme)",
            "org": "ISCA – University of Aveiro",
            "date": "2022 – 2027",
            "note": "Focus on management control, financial analysis and cost accounting. Self-funded working student. "
                    "Deliberate move from Electronics & Systems Engineering (UA) to Finance. Expected completion: January 2027.",
        },
        {
            "role": "Secondary Education — Science & Technology",
            "org": "Agr. de Escolas do Búzio, Vale de Cambra",
            "date": "2013 – 2014",
            "note": "Final average: 15/20 (English 17, Physics 17).",
        },
    ],
    additional=[
        "Category B driving licence (own vehicle).",
        "Technical portfolio: github.com/amfranciscomarques-dot",
    ],
)

PT = dict(COMMON,
    role="Controlling & FP&A  ·  Análise Financeira  ·  Finanças + Python",
    location="Aveiro, Portugal",
    t_profile="Perfil",
    t_skills="Competências",
    t_projects="Projetos em Destaque",
    t_stack="Stack",
    t_experience="Experiência Profissional",
    t_education="Educação",
    t_additional="Outras Informações",
    summary=(
        "Finalista de Finanças (ISCA-UA) orientado para controlo de gestão e FP&A, com um diferencial "
        "raro: além da base financeira, construo as próprias ferramentas. Desenvolvi um modelo de "
        "consolidação financeira multi-entidade que aplica as regras fiscais portuguesas reais (IRC, "
        "derrama, tributação autónoma) e faz investment appraisal (NPV/IRR), validado contra demonstrações "
        "reais de um grupo empresarial. Trabalhador-estudante há vários anos — autonomia elevada, "
        "pensamento analítico e sistémico, e atenção ao detalhe vinda do controlo de qualidade "
        "industrial. Procuro uma função em controlo de gestão / análise financeira, idealmente remota ou híbrida."
    ),
    skills=[
        ("Finanças & Controlling",
         "Controlo de gestão · consolidação multi-entidade · análise financeira · contabilidade de custos "
         "· orçamentação · análise custo-benefício · NPV / IRR · fiscalidade empresarial PT (IRC) · reporting"),
        ("Ferramentas & Dados",
         "Excel avançado (tabelas dinâmicas, modelação) · Power BI · Python (pandas, numpy) · SQL / SQLite"),
        ("Desenvolvimento",
         "FastAPI · Next.js / TypeScript · Git · testes automatizados (pytest) · noções de IA aplicada "
         "(workflows agênticos / LLM)"),
        ("Idiomas", "Português (nativo) · Inglês (C1)"),
        ("Transversais", "Autonomia · rigor analítico · resiliência sob pressão · orientação para a eficiência"),
    ],
    projects=[
        {
            "title": "Modelo de Consolidação Financeira Multi-entidade",
            "url": "github.com/amfranciscomarques-dot/finance-global-model",
            "url_label": "github.com/.../finance-global-model",
            "tag": "Aplicação full-stack de consolidação e reporting de grupo",
            "bullets": [
                "Motor de consolidação: balancetes → demonstrações por entidade → eliminações intragrupo → demonstrações consolidadas do grupo.",
                "Cadeia fiscal portuguesa real: IRC, derrama municipal/estadual, tributação autónoma e benefícios (SIFIDE/RFAI).",
                "Avaliação de investimentos (NPV, IRR, payback descontado) e conversão cambial com taxas de fecho (convenção BCE).",
                "Validado contra as demonstrações reais de um grupo empresarial (figuras 2024), com testes de reconciliação.",
            ],
            "stack": "Next.js · TypeScript · Prisma / SQLite · funções financeiras puras testadas",
        },
        {
            "title": "Toolkit de Matemática Cambial & Arbitragem (FX)",
            "url": "github.com/amfranciscomarques-dot/cross-rates",
            "url_label": "github.com/.../cross-rates",
            "tag": "Biblioteca quantitativa de FX validada contra manuais académicos",
            "bullets": [
                "Cross-rates com microestrutura bid/ask completa e forwards por paridade de taxas de juro (CIP) com convenções de contagem de dias (Act/360, Act/365).",
                "Deteção de arbitragem triangular e geográfica como ciclos num grafo cambial; análise de cobertura (hedging) forward vs money-market.",
                "Núcleo financeiro em precisão decimal, 100% type-checked (mypy --strict) e testado contra exercícios resolvidos de Madura, Shapiro e Eun & Resnick.",
            ],
            "stack": "Python · Decimal · pytest · mypy --strict",
        },
    ],
    projects_note="Outros projetos (pricing de opções, fixed income/ALM, statistical arbitrage, workflows de IA) disponíveis no GitHub.",
    experience=[
        {
            "role": "Técnico de Robótica e Operações Industriais",
            "org": "Polinter · Grupo Polisport",
            "date": "2024 – 2025",
            "bullets": [
                "Otimização de processos produtivos com foco na redução de falhas e tempos de paragem — protegendo as margens operacionais.",
                "Diagnóstico e resolução de problemas técnicos em linha de produção; ponte entre equipas técnicas e a gestão.",
            ],
        },
        {
            "role": "Operador de Controlo de Qualidade",
            "org": "Polinter · Grupo Polisport",
            "date": "2022 – 2024",
            "bullets": [
                "Auditorias de qualidade para clientes automóveis (KTM, Husqvarna, GASGAS); identificação de causas-raiz de defeitos.",
                "Redução de desperdício de material e reporting de dados de produção usados em otimização e controlo de custos.",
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
    ],
    education=[
        {
            "role": "Licenciatura em Finanças (Pós-Laboral)",
            "org": "ISCA – Universidade de Aveiro",
            "date": "2022 – 2027",
            "note": "Foco em controlo de gestão, análise financeira e contabilidade de custos. Trabalhador-estudante "
                    "autofinanciado. Transição consciente de Eng.ª Eletrónica e de Sistemas (UA) para Finanças. "
                    "Conclusão prevista: janeiro de 2027.",
        },
        {
            "role": "12.º Ano — Ciências e Tecnologias",
            "org": "Agr. de Escolas do Búzio, Vale de Cambra",
            "date": "2013 – 2014",
            "note": "Média final: 15 valores (Inglês 17, Física 17).",
        },
    ],
    additional=[
        "Carta de condução Categoria B (viatura própria).",
        "Portfólio técnico: github.com/amfranciscomarques-dot",
    ],
)


if __name__ == "__main__":
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    for tag, data in (("PT", PT), ("EN", EN)):
        doc = Document()
        build(doc, data)
        out = os.path.join(here, f"CV_Antonio_Marques_Controller_{tag}.docx")
        doc.save(out)
        print("wrote", out)
