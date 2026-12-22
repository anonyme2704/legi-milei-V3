# -*- coding: utf-8 -*-
"""Génère l'édition PDF compacte (A4 2 colonnes façon Dalloz/JO) des 50 Codes minimaux français (100 % LEGI)."""
from __future__ import annotations
import pathlib as _pathlib
import sys as _sys

_sys.path.insert(0, str(_pathlib.Path(__file__).resolve().parent))
from donnees_personnelles import MOTS  # noqa: E402

import json
import pathlib
import sys
from pathlib import Path
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_PDF = PROJECT_ROOT / "docs" / "50_CODES_MINIMAUX_FRANCE.pdf"

CODE_ORDER = [
    ("code_civil_minimal/code_civil_minimal.json", "Code civil minimal"),
    ("code_proc_civ_minimal/code_proc_civ_minimal.json", "Code de procédure civile minimal"),
    ("code_proc_civ_exec_minimal/code_proc_civ_exec_minimal.json", "Code des procédures civiles d'exécution minimal"),
    ("code_penal_minimal/code_penal_minimal.json", "Code pénal minimal (fermeté constitutionnelle)"),
    ("code_proc_pen_minimal/code_proc_pen_minimal.json", "Code de procédure pénale minimal"),
    ("code_penitentiaire_minimal/code_penitentiaire_minimal.json", "Code pénitentiaire minimal (41-bis)"),
    ("code_cjpm_minimal/code_cjpm_minimal.json", "Code de la justice pénale des mineurs (CJPM) minimal"),
    ("code_travail_minimal/code_travail_minimal.json", "Code du travail minimal"),
    ("code_cgi_minimal/code_cgi_minimal.json", "CGI & Procédures fiscales minimal"),
    ("code_cibs_minimal/code_cibs_minimal.json", "CIBS (Impositions biens & services) minimal"),
    ("code_commerce_minimal/code_commerce_minimal.json", "Code de commerce minimal"),
    ("code_conso_minimal/code_conso_minimal.json", "Code de la consommation minimal"),
    ("code_comofi_minimal/code_comofi_minimal.json", "Code monétaire et financier minimal"),
    ("code_assurances_minimal/code_assurances_minimal.json", "Code des assurances minimal"),
    ("code_mutualite_minimal/code_mutualite_minimal.json", "Code de la mutualité minimal"),
    ("code_commande_publique_minimal/code_commande_publique_minimal.json", "Code de la commande publique minimal"),
    ("code_pi_minimal/code_pi_minimal.json", "Code de la propriété intellectuelle minimal"),
    ("code_activites_minimal/code_activites_minimal.json", "Code unique Artisanat, Tourisme, Sport & Cinéma"),
    ("code_douanes_minimal/code_douanes_minimal.json", "Code des douanes minimal"),
    ("code_sante_minimal/code_sante_minimal.json", "Code de la santé publique minimal"),
    ("code_secu_minimal/code_secu_minimal.json", "Code de la sécurité sociale minimal"),
    ("code_pensions_minimal/code_pensions_minimal.json", "Code unique des pensions (3 codes) minimal"),
    ("code_casf_minimal/code_casf_minimal.json", "Code de l'action sociale et des familles (CASF) minimal"),
    ("code_education_minimal/code_education_minimal.json", "Code de l'éducation minimal"),
    ("code_recherche_minimal/code_recherche_minimal.json", "Code de la recherche minimal"),
    ("code_urba_construction_minimal/code_urba_construction_minimal.json", "Code Construction & Urbanisme minimal"),
    ("code_environnement_minimal/code_environnement_minimal.json", "Code de l'environnement minimal"),
    ("code_rural_minimal/code_rural_minimal.json", "Code rural & pêche maritime minimal"),
    ("code_transports_minimal/code_transports_minimal.json", "Code des transports minimal"),
    ("code_route_minimal/code_route_minimal.json", "Code de la route minimal"),
    ("code_voirie_minimal/code_voirie_minimal.json", "Code de la voirie routière minimal"),
    ("code_energie_minimal/code_energie_minimal.json", "Code de l'énergie minimal"),
    ("code_cpce_minimal/code_cpce_minimal.json", "CPCE (Télécoms & Postes) minimal"),
    ("code_patrimoine_minimal/code_patrimoine_minimal.json", "Code du patrimoine minimal"),
    ("code_minier_minimal/code_minier_minimal.json", "Code minier minimal"),
    ("code_forestier_minimal/code_forestier_minimal.json", "Code forestier minimal"),
    ("code_expropriation_minimal/code_expropriation_minimal.json", "Code de l'expropriation minimal"),
    ("code_cgct_minimal/code_cgct_minimal.json", "Code général des collectivités territoriales (CGCT) minimal"),
    ("code_cgfp_minimal/code_cgfp_minimal.json", "Code général de la fonction publique (CGFP) minimal"),
    ("code_cg3p_minimal/code_cg3p_minimal.json", "CG3P (Propriété des personnes publiques) minimal"),
    ("code_crpa_minimal/code_crpa_minimal.json", "CRPA (Relations public-administration) minimal"),
    ("code_electoral_minimal/code_electoral_minimal.json", "Code électoral minimal"),
    ("code_cja_minimal/code_cja_minimal.json", "Code de justice administrative (CJA) minimal"),
    ("code_coj_minimal/code_coj_minimal.json", "Code de l'organisation judiciaire (COJ) minimal"),
    ("code_cjf_minimal/code_cjf_minimal.json", "Code des juridictions financières (CJF) minimal"),
    ("code_csi_minimal/code_csi_minimal.json", "Code de la sécurité intérieure minimal"),
    ("code_ceseda_minimal/code_ceseda_minimal.json", "CESEDA (Étrangers & Asile) minimal"),
    ("code_defense_minimal/code_defense_minimal.json", "Code de la défense minimal"),
    ("code_justice_mil_sn_minimal/code_justice_mil_sn_minimal.json", "Code unique Justice militaire & Service national"),
    ("code_cloture_minimal/code_cloture_minimal.json", "Code de clôture Outre-mer, Distinctions & Micro-codes (7 codes)"),
]


def register_fonts() -> tuple[str, str, str]:
    fonts_dir = pathlib.Path(r"C:\Windows\Fonts")
    candidates = [
        ("Calibri", "calibri.ttf", "calibrib.ttf", "calibrii.ttf"),
        ("Arial", "arial.ttf", "arialbd.ttf", "ariali.ttf"),
        ("SegoeUI", "segoeui.ttf", "segoeuib.ttf", "segoeuii.ttf"),
    ]
    for name, reg, bold, ital in candidates:
        if (fonts_dir / reg).exists() and (fonts_dir / bold).exists():
            pdfmetrics.registerFont(TTFont(name, str(fonts_dir / reg)))
            pdfmetrics.registerFont(TTFont(f"{name}-Bold", str(fonts_dir / bold)))
            if (fonts_dir / ital).exists():
                pdfmetrics.registerFont(TTFont(f"{name}-Italic", str(fonts_dir / ital)))
            else:
                pdfmetrics.registerFont(TTFont(f"{name}-Italic", str(fonts_dir / reg)))
            pdfmetrics.registerFontFamily(
                name,
                normal=name,
                bold=f"{name}-Bold",
                italic=f"{name}-Italic",
                boldItalic=f"{name}-Bold",
            )
            return name, f"{name}-Bold", f"{name}-Italic"
    return "Helvetica", "Helvetica-Bold", "Helvetica-Oblique"


def main() -> int:
    f_reg, f_bold, f_ital = register_fonts()
    datasets = []
    tot_old_a = tot_new_a = tot_old_w = tot_new_w = tot_eu_ok = tot_eu_tot = 0
    for rel, label in CODE_ORDER:
        d = json.loads((PROJECT_ROOT / rel).read_text(encoding="utf-8"))
        ba = d["before_after"]
        cc = d["compiler_checks"]
        tot_old_a += ba["old_articles"]
        tot_new_a += ba["new_articles"]
        tot_old_w += ba["old_words"]
        tot_new_w += ba["new_words"]
        tot_eu_ok += cc["eu_requirements_ok"]
        tot_eu_tot += cc["eu_requirements_total"]
        datasets.append((label, d))

    regl = {c["slug"]: c["articles"] for c in json.loads((PROJECT_ROOT / "data" / "reglementaire_50_codes.json").read_text(encoding="utf-8"))["codes"]}
    tot_r = sum(len(v) for v in regl.values())
    tot_all = tot_new_a + tot_r  # LEGI compte loi + règlement : on compare à périmètre égal
    tot_all_w = tot_new_w + sum(len(a["texte"].split()) for v in regl.values() for a in v)
    red_a = round((1 - tot_all / max(1, tot_old_a)) * 100, 1)
    red_w = round((1 - tot_all_w / max(1, tot_old_w)) * 100, 1)
    today = datetime.now().strftime("%d/%m/%Y")

    W, H = A4
    mx, my, gutter = 10 * mm, 11 * mm, 4.5 * mm
    col_w = (W - 2 * mx - gutter) / 2
    frame_h = H - 2 * my - 6 * mm

    def on_cover(canvas, doc):
        canvas.saveState()
        canvas.setFont(f_reg, 7.5)
        canvas.setFillColor(colors.HexColor("#64748b"))
        canvas.drawCentredString(W / 2, 7 * mm, f"Édition intégrale des 50 Codes minimaux français (100 % LEGI) · Générée le {today}")
        canvas.restoreState()

    def on_body(canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#cbd5e1"))
        canvas.setLineWidth(0.4)
        canvas.line(mx, H - 9 * mm, W - mx, H - 9 * mm)
        canvas.line(mx, 9.5 * mm, W - mx, 9.5 * mm)
        canvas.setFont(f_bold, 6.8)
        canvas.setFillColor(colors.HexColor("#334155"))
        canvas.drawString(mx, H - 7.8 * mm, "50 CODES MINIMAUX FRANÇAIS — 100 % DU DROIT CODIFIÉ (LEGI)")
        canvas.setFont(f_reg, 6.8)
        canvas.drawRightString(W - mx, H - 7.8 * mm, f"{tot_old_a:,} → {tot_all:,} articles, loi et règlement (-{red_a} %) · Plancher UE & Constitution".replace(",", " "))
        canvas.drawString(mx, 6.5 * mm, "https://anonyme2704.github.io/legi-milei-V3/codes-minimaux.html · Licence CC-BY-4.0")
        canvas.setFont(f_bold, 7.2)
        canvas.drawRightString(W - mx, 6.5 * mm, f"Page {doc.page}")
        canvas.restoreState()

    doc = BaseDocTemplate(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=mx,
        rightMargin=mx,
        topMargin=my + 2 * mm,
        bottomMargin=my,
        title="50 Codes minimaux français — 100 % du droit codifié (LEGI)",
        author="Legi-Milei V3",
    )
    cover_frame = Frame(mx, my, W - 2 * mx, H - 2 * my, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    col1 = Frame(mx, my + 1 * mm, col_w, frame_h, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    col2 = Frame(mx + col_w + gutter, my + 1 * mm, col_w, frame_h, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="Cover", frames=[cover_frame], onPage=on_cover),
        PageTemplate(id="TwoCol", frames=[col1, col2], onPage=on_body),
    ])

    st_title = ParagraphStyle("T", fontName=f_bold, fontSize=18, leading=21, textColor=colors.HexColor("#0f172a"), alignment=TA_CENTER, spaceAfter=4)
    st_sub = ParagraphStyle("Sub", fontName=f_reg, fontSize=9.5, leading=12.5, textColor=colors.HexColor("#334155"), alignment=TA_CENTER, spaceAfter=8)
    st_code = ParagraphStyle(
        "CodeH",
        fontName=f_bold,
        fontSize=9.0,
        leading=10.8,
        textColor=colors.white,
        backColor=colors.HexColor("#0f172a"),
        borderPadding=(3, 4, 3, 4),
        spaceBefore=6,
        spaceAfter=2.5,
        keepWithNext=True,
    )
    st_code_meta = ParagraphStyle("CodeMeta", fontName=f_ital, fontSize=6.7, leading=8.0, textColor=colors.HexColor("#475569"), spaceAfter=2.5, keepWithNext=True)
    st_livre = ParagraphStyle("LivreH", fontName=f_bold, fontSize=7.6, leading=9.0, textColor=colors.HexColor("#1e3a8a"), spaceBefore=3.5, spaceAfter=1.2, keepWithNext=True)
    st_art = ParagraphStyle("Art", fontName=f_reg, fontSize=7.2, leading=8.4, textColor=colors.HexColor("#0f172a"), alignment=TA_JUSTIFY, spaceAfter=2.0)
    st_toc_cell = ParagraphStyle("TocC", fontName=f_reg, fontSize=6.8, leading=8.0, textColor=colors.HexColor("#0f172a"))
    st_toc_hdr = ParagraphStyle("TocH", fontName=f_bold, fontSize=7.0, leading=8.2, textColor=colors.white)

    story = []
    # --- PAGE 1 : COUVERTURE & SOMMAIRE COMPACT ---
    story.append(Paragraph("LES 50 CODES MINIMAUX FRANÇAIS", st_title))
    story.append(Paragraph(
        f"<b>100 % des 68 codes officiels (LEGI) réécrits « feuille blanche »</b> · "
        f"{tot_old_a:,} → <b>{tot_all:,} articles (-{red_a} %)</b>, dont {tot_new_a:,} de loi reproduits ici et {tot_r:,} de décret · "
        f"{tot_old_w:,} → <b>{tot_all_w:,} mots (-{red_w} %)</b><br/>"
        f"Strict plancher UE ({tot_eu_ok}/{tot_eu_tot} exigences ancrées sur EUR-Lex CELLAR) · "
        f"100 % compatible bloc de constitutionnalité (0 révision constitutionnelle) · Édition compacte {today}".replace(",", " "),
        st_sub,
    ))

    # Sommaire en 2 colonnes côte à côte (25 codes à gauche, 25 à droite) sur la page 1 !
    half = 25
    toc_rows = [[
        Paragraph("#", st_toc_hdr), Paragraph("Code minimal (1–25)", st_toc_hdr), Paragraph("Art.", st_toc_hdr),
        Paragraph("#", st_toc_hdr), Paragraph("Code minimal (26–50)", st_toc_hdr), Paragraph("Art.", st_toc_hdr),
    ]]
    for i in range(half):
        l1, d1 = datasets[i]
        l2, d2 = datasets[i + half]
        b1, b2 = d1["before_after"], d2["before_after"]
        toc_rows.append([
            Paragraph(f"<b>{i+1}</b>", st_toc_cell),
            Paragraph(escape(l1), st_toc_cell),
            Paragraph(f"{b1['old_articles']:,}→<b>{b1['new_articles'] + len(regl[Path(CODE_ORDER[i][0]).stem])}</b>".replace(",", " "), st_toc_cell),
            Paragraph(f"<b>{i+half+1}</b>", st_toc_cell),
            Paragraph(escape(l2), st_toc_cell),
            Paragraph(f"{b2['old_articles']:,}→<b>{b2['new_articles'] + len(regl[Path(CODE_ORDER[i + half][0]).stem])}</b>".replace(",", " "), st_toc_cell),
        ])
    t = Table(toc_rows, colWidths=[6.5 * mm, 68 * mm, 19.5 * mm, 7.5 * mm, 68 * mm, 20.5 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f172a")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#cbd5e1")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 2.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
        ("LEFTPADDING", (0, 0), (-1, -1), 2.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    story.append(t)
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph(
        "<b>Note éditoriale & appel à contributions :</b> cette édition intégrale rassemble les 2 903 articles de loi des 50 codes minimaux "
        "dans une mise en page juridique compacte A4 sur deux colonnes. L'approche étant volontairement très minimaliste, toute suggestion d'ajout, "
        "de garde-fou ou d'amendement peut être soumise sur <b>https://github.com/anonyme2704/legi-milei-V3</b>.",
        ParagraphStyle("Note", fontName=f_reg, fontSize=7.4, leading=9.2, textColor=colors.HexColor("#334155"), alignment=TA_JUSTIFY),
    ))
    story.append(NextPageTemplate("TwoCol"))
    story.append(PageBreak())

    # --- CORPS : LES 50 CODES EN CONTINU SUR 2 COLONNES ---
    for idx, (label, d) in enumerate(datasets, 1):
        ba = d["before_after"]
        cc = d["compiler_checks"]
        d_slug = Path(CODE_ORDER[idx - 1][0]).stem
        story.append(Paragraph(f"{idx}. {escape(label)}", st_code))
        story.append(Paragraph(
            f"Remplace {ba['old_articles']:,} art. (loi et règlement) → <b>{ba['new_articles']} art. de loi</b> et {len(regl[d_slug])} de décret · "
            f"{ba['new_words']:,} mots · Socle UE : {cc['eu_requirements_ok']}/{cc['eu_requirements_total']} CELLAR".replace(",", " "),
            st_code_meta,
        ))
        cur_livre = None
        for a in d["articles"]:
            lv = a.get("livre", "")
            if lv and lv != cur_livre:
                cur_livre = lv
                story.append(Paragraph(escape(lv), st_livre))
            num = a["num"]
            titre = escape(a.get("titre", ""))
            texte = escape(a.get("texte", "")).replace("\n", "<br/>")
            story.append(Paragraph(f"<b>Art. {num} — {titre}.</b> {texte}", st_art))

    doc.build(story)

    import fitz
    pdf = fitz.open(str(OUT_PDF))
    pages = len(pdf)
    full_txt = "\n".join(p.get_text("text") for p in pdf).lower()
    pdf.close()
    pii = [w for w in MOTS if w in full_txt]
    size_kb = OUT_PDF.stat().st_size / 1024
    est_old_pages = round(pages * (tot_old_w / max(1, tot_new_w)))
    print(f"PDF OK -> {OUT_PDF}")
    print(f"Pages : {pages} pages A4 (2 colonnes) | Taille : {size_kb:.0f} Ko ({size_kb/1024:.2f} Mo)")
    print(f"Mots : {tot_new_w:,} vs {tot_old_w:,} mots actuels (~{est_old_pages:,} pages au même format !)")
    print("ZERO_PII_OK" if not pii else f"PII_FOUND: {pii}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
