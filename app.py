"""Portfolio de MWALI IDONGE Jacob : application Flask prête pour la production."""
import os
from datetime import date

from flask import Flask, Response, jsonify, render_template, request
from werkzeug.middleware.proxy_fix import ProxyFix

import contenu as c
from cv import construire_cv
from icones import icone
app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 60 * 60 * 24 * 7
app.json.ensure_ascii = False
app.add_template_global(icone, "ico")  # {{ ico("shield") }} dans le gabarit

PHOTO_NOMS = tuple(f"{n}.{e}" for n in ("photo", "jacob") for e in ("jpg", "jpeg", "png", "webp"))


def trouver_photo():
    """Retourne le nom du fichier photo placé dans /static, sinon None."""
    for nom in PHOTO_NOMS:
        if os.path.exists(os.path.join(app.static_folder, nom)):
            return nom
    return None


def version_statique():
    """Change quand style.css ou app.js changent : évite les caches périmés."""
    try:
        return str(int(max(os.path.getmtime(os.path.join(app.static_folder, f))
                           for f in ("style.css", "app.js"))))
    except OSError:
        return "1"


@app.template_global()
def static_existe(chemin):
    return bool(chemin) and os.path.exists(os.path.join(app.static_folder, chemin))


def racine():
    return (c.PROFIL["site_url"] or request.url_root).rstrip("/") + "/"


def page(lang, statut=200):
    base = racine()
    t = c.CONTENU[lang]
    html = render_template(
        "index.html", p=c.PROFIL, t=t, ui=t["ui"], lang=lang, projets=c.PROJETS, marquee=c.MARQUEE,
        photo=trouver_photo(), v=version_statique(), wa=c.PROFIL["tel"].lstrip("+"),
        base=base, url_fr=base, url_en=base + "en", annee=date.today().year,
        cle_mail=os.environ.get("WEB3FORMS_KEY") or c.PROFIL["web3forms_key"],
        og_image=base + "static/og.png",
    )
    return html, statut


@app.route("/")
def accueil():
    return page("fr")


@app.route("/en")
@app.route("/en/")
def accueil_en():
    return page("en")


def cv_reponse(lang):
    photo = trouver_photo()
    chemin = os.path.join(app.static_folder, photo) if photo else None
    pdf = construire_cv(lang, c.PROFIL, c.CONTENU[lang], c.PROJETS, chemin)
    nom = "CV-Jacob-Idonge.pdf" if lang == "fr" else "Resume-Jacob-Idonge.pdf"
    return Response(pdf, mimetype="application/pdf",
                    headers={"Content-Disposition": f'inline; filename="{nom}"'})


@app.route("/cv.pdf")
def cv_fr():
    return cv_reponse("fr")


@app.route("/cv-en.pdf")
def cv_en():
    return cv_reponse("en")


@app.route("/contact.vcf")
def vcard():
    """Fiche contact téléchargeable : un clic et mon numéro est dans leur téléphone."""
    p = c.PROFIL
    nom, *prenoms = p["nom"].split()
    lignes = [
        "BEGIN:VCARD", "VERSION:3.0",
        f"N:{nom};{' '.join(prenoms)};;;", f"FN:{p['prenom']} {nom}",
        f"TITLE:{c.CONTENU['fr']['titre']}", f"TEL;TYPE=CELL:{p['tel']}", f"EMAIL:{p['email']}",
        f"ADR;TYPE=WORK:;;;{p['ville']};;;", f"URL:{racine()}", "END:VCARD",
    ]
    return Response("\r\n".join(lignes) + "\r\n", mimetype="text/vcard",
                    headers={"Content-Disposition": "attachment; filename=Jacob-Idonge.vcf"})


@app.route("/robots.txt")
def robots():
    return Response(f"User-agent: *\nAllow: /\nSitemap: {racine()}sitemap.xml\n", mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap():
    b = racine()
    xml = ('<?xml version="1.0" encoding="UTF-8"?>'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
           f'<url><loc>{b}</loc><xhtml:link rel="alternate" hreflang="fr" href="{b}"/>'
           f'<xhtml:link rel="alternate" hreflang="en" href="{b}en"/></url>'
           f'<url><loc>{b}en</loc><xhtml:link rel="alternate" hreflang="fr" href="{b}"/>'
           f'<xhtml:link rel="alternate" hreflang="en" href="{b}en"/></url></urlset>')
    return Response(xml, mimetype="application/xml")


@app.route("/healthz")
def healthz():
    """Utilisé par l'hébergeur pour vérifier que le site est vivant."""
    return jsonify(status="ok")


@app.after_request
def entetes(resp):
    resp.headers.setdefault("X-Content-Type-Options", "nosniff")
    resp.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
    resp.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    resp.headers.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
    return resp


@app.errorhandler(404)
def introuvable(_):
    lang = "en" if request.path.startswith("/en") else "fr"
    return page(lang, 404)


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=os.environ.get("DEBUG") == "1",
            port=int(os.environ.get("PORT", 5000)))