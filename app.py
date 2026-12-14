"""Portfolio de MWALI IDONGE Jacob : application Flask prête pour la production."""
import os
from datetime import date

from flask import Flask, Response, jsonify, render_template, request, url_for
from werkzeug.middleware.proxy_fix import ProxyFix

import contenu as c

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 60 * 60 * 24 * 7
app.json.ensure_ascii = False

PHOTO_NOMS = ("photo.jpg", "photo.jpeg", "photo.png", "photo.webp")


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


@app.route("/")
def accueil():
    photo = trouver_photo()
    base = (c.PROFIL["site_url"] or request.url_root).rstrip("/") + "/"
    return render_template(
        "index.html", p=c.PROFIL, c=c, photo=photo, v=version_statique(),
        wa=c.PROFIL["tel"].lstrip("+"), base=base, annee=date.today().year,
        og_image=base + "static/og.png",
    )


@app.route("/contact.vcf")
def vcard():
    """Fiche contact téléchargeable : un clic et mon numéro est dans leur téléphone."""
    p = c.PROFIL
    nom, *prenoms = p["nom"].split()
    lignes = [
        "BEGIN:VCARD", "VERSION:3.0",
        f"N:{nom};{' '.join(prenoms)};;;", f"FN:{p['prenom']} {nom}",
        f"TITLE:{p['titre']}", f"TEL;TYPE=CELL:{p['tel']}", f"EMAIL:{p['email']}",
        f"ADR;TYPE=WORK:;;;{p['ville']};;;", f"URL:{request.url_root}", "END:VCARD",
    ]
    return Response("\r\n".join(lignes) + "\r\n", mimetype="text/vcard",
                    headers={"Content-Disposition": "attachment; filename=Jacob-Idonge.vcf"})


@app.route("/robots.txt")
def robots():
    return Response(f"User-agent: *\nAllow: /\nSitemap: {request.url_root}sitemap.xml\n",
                    mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap():
    xml = ('<?xml version="1.0" encoding="UTF-8"?>'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
           f"<url><loc>{request.url_root}</loc><changefreq>monthly</changefreq></url></urlset>")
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
    return render_template("index.html", p=c.PROFIL, c=c, photo=trouver_photo(), v=version_statique(),
                           wa=c.PROFIL["tel"].lstrip("+"), base=request.url_root, annee=date.today().year,
                           og_image=request.url_root + "static/og.png"), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=os.environ.get("DEBUG") == "1",
            port=int(os.environ.get("PORT", 5000)))
