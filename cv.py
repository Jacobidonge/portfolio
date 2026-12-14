"""Génération du CV en PDF (une page A4) à partir de contenu.py. Aucune donnée à saisir deux fois."""
from io import BytesIO

from PIL import Image
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.platypus import Frame, KeepInFrame, Paragraph, Spacer

INK = colors.HexColor("#25152e")
CREAM = colors.HexColor("#f6e9da")
ORANGE = colors.HexColor("#e0482a")
AMBER = colors.HexColor("#ffb347")
MUTED = colors.HexColor("#6b5961")
SOFT = colors.HexColor("#cdb9c4")


def _photo_carree(chemin):
    im = Image.open(chemin).convert("RGB")
    cote = min(im.size)
    x = (im.width - cote) // 2
    im = im.crop((x, 0, x + cote, cote)).resize((420, 420))
    buf = BytesIO()
    im.save(buf, "JPEG", quality=88)
    buf.seek(0)
    return ImageReader(buf)


def _style(nom, **kw):
    base = dict(fontName="Helvetica", fontSize=9, leading=12.5, textColor=INK)
    base.update(kw)
    return ParagraphStyle(nom, **base)


def construire_cv(lang, profil, t, projets, chemin_photo=None):
    W, H = A4
    SB = 66 * mm  # largeur colonne gauche
    buf = BytesIO()
    cv = canvas.Canvas(buf, pagesize=A4)
    cv.setTitle(f"CV {profil['nom']}" if lang == "fr" else f"Résumé {profil['nom']}")
    cv.setAuthor(profil["nom"])
    L = t["cv"]

    # --- Colonne gauche
    cv.setFillColor(INK)
    cv.rect(0, 0, SB, H, stroke=0, fill=1)
    # soleil rayé
    cx, cy, r = SB / 2, H - 38 * mm, 21 * mm
    cv.setFillColor(AMBER)
    cv.circle(cx, cy, r, stroke=0, fill=1)
    cv.setFillColor(ORANGE)
    p = cv.beginPath(); p.rect(0, 0, SB, cy - 2 * mm); cv.saveState(); cv.clipPath(p, stroke=0, fill=0)
    cv.circle(cx, cy, r, stroke=0, fill=1); cv.restoreState()
    cv.setFillColor(INK)
    for dy, h in [(8, 1.0), (11.5, 1.5), (15, 2.1), (18.5, 2.7)]:
        cv.rect(cx - r, cy - dy * mm, 2 * r, h * mm, stroke=0, fill=1)

    if chemin_photo:
        try:
            img = _photo_carree(chemin_photo)
            pr = 17 * mm
            cv.saveState()
            pth = cv.beginPath(); pth.circle(cx, cy, pr); cv.clipPath(pth, stroke=0, fill=0)
            cv.drawImage(img, cx - pr, cy - pr, 2 * pr, 2 * pr)
            cv.restoreState()
            cv.setStrokeColor(CREAM); cv.setLineWidth(1.6); cv.circle(cx, cy, pr, stroke=1, fill=0)
        except Exception:
            pass

    side_h = ParagraphStyle("sh", fontName="Helvetica-Bold", fontSize=7.8, leading=10, textColor=AMBER, spaceAfter=3)
    side_t = ParagraphStyle("st", fontName="Helvetica", fontSize=8.6, leading=11.8, textColor=CREAM)
    side_s = ParagraphStyle("ss", parent=side_t, textColor=SOFT, fontSize=7.8)

    def titre(txt):
        return Paragraph(txt.upper(), side_h)

    contact = [
        titre(L["contact"]),
        Paragraph(profil["tel_affiche"], side_t),
        Paragraph(profil["email"], side_t),
        Paragraph(profil["ville"], side_t),
    ]
    if profil.get("github"):
        contact.append(Paragraph(profil["github"].replace("https://", ""), side_t))
    contact.append(Spacer(1, 7))
    comp = [titre(L["competences"])]
    for _cat, _ico, groupe, items in t["competences"]:
        comp.append(Paragraph(f"<b>{groupe}</b>", ParagraphStyle("g", parent=side_t, fontSize=8.2, textColor=CREAM)))
        comp.append(Paragraph(", ".join(items[:5]), side_s))
        comp.append(Spacer(1, 3.2))
    langs = [Spacer(1, 4), titre(L["langues"])] + [Paragraph(x, side_t) for x in t["langues"]]
    Frame(8 * mm, 8 * mm, SB - 16 * mm, H - 68 * mm, 0, 0, 0, 0, showBoundary=0).addFromList(
        [KeepInFrame(SB - 16 * mm, H - 68 * mm, contact + comp + langs, mode="shrink")], cv)

    # --- Colonne droite
    X = SB + 11 * mm
    wd = W - X - 12 * mm
    cv.setFillColor(INK); cv.setFont("Helvetica-Bold", 25)
    cv.drawString(X, H - 24 * mm, profil["nom"])
    cv.setFillColor(ORANGE); cv.setFont("Helvetica-Bold", 11.2)
    cv.drawString(X, H - 31 * mm, t["titre"])
    cv.setFillColor(MUTED); cv.setFont("Helvetica", 9)
    cv.drawString(X, H - 36.5 * mm, t["ui"]["hero_roles"])
    cv.setStrokeColor(ORANGE); cv.setLineWidth(1.8); cv.line(X, H - 41 * mm, X + 18 * mm, H - 41 * mm)

    h = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=8.6, leading=11, textColor=ORANGE, spaceBefore=9, spaceAfter=4)
    body = _style("b", textColor=INK, fontSize=9.2, leading=13)
    role = _style("r", fontName="Helvetica-Bold", fontSize=10.4, leading=13, textColor=INK)
    where = _style("w", fontSize=8.8, textColor=ORANGE, leading=11.5)
    small = _style("s", fontSize=8.8, leading=12.2, textColor=MUTED)
    bullet = _style("bu", fontSize=8.8, leading=12, leftIndent=9, bulletIndent=0, textColor=INK)

    flow = [Paragraph(L["profil"].upper(), ParagraphStyle("h0", parent=h, spaceBefore=0)),
            Paragraph(L["resume"], body),
            Paragraph(L["experiences"].upper(), h)]
    for periode, titre_x, lieu, texte, pts in t["experiences"]:
        flow += [Paragraph(titre_x, role), Paragraph(f"{lieu} · {periode}", where), Spacer(1, 2),
                 Paragraph(texte, small)]
        flow += [Paragraph(pt, bullet, bulletText="•") for pt in pts]
        flow.append(Spacer(1, 7))
    flow.append(Paragraph(L["projets"].upper(), h))
    for pr in projets:
        # le CV ne présente que de vraies réalisations, et pas celles déjà citées dans les expériences
        if pr.get("statut") == "concept" or pr[lang]["nom"] in [e[2] for e in t["experiences"]]:
            continue
        d = pr[lang]
        etiquette = ""
        flow += [Paragraph(f"<b>{d['nom']}</b>{etiquette} · <font color='#e0482a'>{d['type']}</font>",
                           _style("pt", fontSize=9.3, leading=12.5)),
                 Paragraph(d["texte"], small),
                 Paragraph(" / ".join(pr["tech"]), _style("tc", fontSize=8, textColor=MUTED, leading=11)),
                 Spacer(1, 5.5)]
    top = H - 45 * mm
    Frame(X, 10 * mm, wd, top - 10 * mm, 0, 0, 0, 0, showBoundary=0).addFromList(
        [KeepInFrame(wd, top - 10 * mm, flow, mode="shrink")], cv)

    cv.setStrokeColor(AMBER); cv.setLineWidth(2.2); cv.line(SB, 0, W, 0)
    cv.showPage()
    cv.save()
    return buf.getvalue()