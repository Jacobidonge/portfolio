# Portfolio de MWALI IDONGE Jacob (Python + Flask)

Site vitrine moderne : accueil, à propos, compétences et projets, expériences, contact.
Menu fixe + hamburger mobile, mode clair/sombre, défilement fluide, SEO, partage WhatsApp.

## 1. Lancer chez vous (Python 3.10+)
    python -m venv .venv
    .venv\Scripts\activate          # Windows   (Linux/Mac : source .venv/bin/activate)
    pip install -r requirements.txt
    python app.py
Ouvrez http://127.0.0.1:5000

## 2. Personnaliser (sans toucher au HTML)
- **Tous les textes** : `contenu.py` (profil, compétences, projets, expériences, liens GitHub/LinkedIn).
- **Votre photo** : déposez `static/photo.jpg` (portrait ou carré) et rechargez. Elle remplace les initiales « MJ ».
- **Remplacez les « Projets type »** par vos vraies réalisations dans `PROJETS` (nom, texte, tech, lien, `concept: False`).
- Vérifiez `LANGUES`, `CHIFFRES` (ex. « 24 h ») et gardez uniquement les compétences que vous maîtrisez.
- Après avoir mis votre adresse finale dans `site_url` (contenu.py), le lien partagé affiche la bonne image.
- Image de partage : `python tools/make_og.py` (régénère `static/og.png`).

## 3. Mettre en ligne GRATUITEMENT aujourd'hui (Render, le plus simple)
1. Créez un dépôt GitHub `portfolio` et poussez le dossier :

       git init
       git add .
       git commit -m "Mon portfolio"
       git branch -M main
       git remote add origin https://github.com/VOTRE_COMPTE/portfolio.git
       git push -u origin main

2. Sur https://render.com : **New > Blueprint** (ou Web Service), choisissez le dépôt.
   Le fichier `render.yaml` configure tout. Cliquez **Deploy**.
3. Votre site est en ligne sur `https://jacob-idonge.onrender.com` (ou similaire). Chaque `git push` le met à jour.

Note : le plan gratuit s'endort après inactivité (premier chargement ~30 s). Pour un site toujours rapide : plan payant, ou un service comme UptimeRobot qui visite `/healthz` toutes les 10 min.

### Autres options (déjà prêtes)
- **Railway / Koyeb / Heroku** : le `Procfile` suffit.
- **Fly.io / VPS / tout hébergeur Docker** : `docker build -t portfolio . && docker run -p 8000:8000 portfolio`
- **PythonAnywhere** : importez le dépôt, créez une Web app Flask, pointez le WSGI vers `app:app`.
- **Nom de domaine** (ex. jacobidonge.com) : ajoutez-le dans les réglages « Custom domain » de l'hébergeur. HTTPS est automatique.

## 4. Se faire voir
- Ajoutez le lien dans votre bio WhatsApp, Facebook, LinkedIn, Instagram, GitHub.
- Texte à publier :
> Bonjour ! Je suis MWALI IDONGE Jacob, ingénieur en génie informatique à Kinshasa. Je crée des sites web et des applications Android et iOS, du design jusqu'à la mise en ligne. Une idée ? Parlons-en : [VOTRE LIEN] · WhatsApp +243 813 417 315
- Inscrivez le site sur Google Search Console (le `sitemap.xml` est déjà fourni).
