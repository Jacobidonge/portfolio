"""
TOUT LE CONTENU DU SITE SE MODIFIE ICI.
Pas besoin de toucher au HTML : changez les textes, sauvegardez, relancez.
"""

PROFIL = {
    "nom": "MWALI IDONGE Jacob",
    "prenom": "Jacob",
    "initiales": "MJ",
    "titre": "Ingénieur civil en génie informatique",
    "ecole": "Faculté polytechnique",
    "ville": "Kinshasa, RD Congo",
    "email": "jacobidonge243@gmail.com",
    "tel": "+243813417315",
    "tel_affiche": "+243 813 417 315",
    "disponible": True,  # affiche le badge « Disponible pour de nouveaux projets »
    # Mettez vos vrais liens (laissez "" pour masquer le bouton)
    "github": "",
    "linkedin": "",
    "facebook": "",
    "site_url": "https://jacob-idonge.onrender.com",  # votre adresse finale, ex. https://jacob-idonge.onrender.com
}

ACCROCHE_TITRE = "J'ai une idée ?"
ACCROCHE_SUITE = "Je la transforme en application qui marche."
ACCROCHE_TEXTE = (
    "Ingénieur civil en génie informatique, je conçois et je livre des sites web, "
    "des applications Android et iOS et les serveurs qui les font tourner. "
    "Du premier croquis jusqu'à la mise en ligne, vous avez un seul interlocuteur."
)

# Mots qui défilent sous le nom (effet machine à écrire)
ROLES = [
    "Développeur Full Stack",
    "Développeur Android et iOS",
    "Créateur d'applications web",
    "Ingénieur en génie informatique",
]

CHIFFRES = [
    ("3", "plateformes maîtrisées : Web, Android, iOS"),
    ("1", "interlocuteur du design à la mise en ligne"),
    ("24 h", "pour une première réponse à votre message"),
]

A_PROPOS = [
    "Je m'appelle Jacob. Ingénieur civil en génie informatique formé à la Faculté polytechnique, "
    "je construis des produits numériques complets : l'écran que l'on touche, le serveur qui répond "
    "et la base de données qui garde tout en ordre.",
    "Ma formation d'ingénieur me donne une méthode : comprendre le vrai besoin, choisir la solution la "
    "plus simple qui tient dans la durée, puis la livrer proprement. Pas de jargon inutile, pas de "
    "surprise à la fin.",
    "Je travaille depuis Kinshasa avec des clients et des équipes partout où il y a une connexion. "
    "Je pense mobile d'abord, parce que c'est ainsi que vos utilisateurs vous trouveront.",
]

ATOUTS = [
    ("Vision d'ingénieur", "Architecture solide, code propre et pensé pour évoluer."),
    ("Un seul interlocuteur", "Web, mobile et serveur : personne d'autre à coordonner."),
    ("Livré en ligne", "Votre produit est déployé, testé et utilisable le jour J."),
    ("Suivi après livraison", "Corrections, évolutions et conseils : je reste joignable."),
]

SERVICES = [
    ("globe", "Sites et applications web",
     "Vitrine, plateforme de gestion, tableau de bord ou boutique : rapide, sécurisé, beau sur tous les écrans."),
    ("phone", "Applications mobiles Android et iOS",
     "Applications natives ou multiplateformes, fluides, avec notifications et mode hors connexion."),
    ("server", "API et bases de données",
     "Un serveur fiable qui relie vos applications, authentifie vos utilisateurs et protège vos données."),
    ("rocket", "Mise en ligne et maintenance",
     "Hébergement, nom de domaine, HTTPS, sauvegardes et mises à jour : tout fonctionne sans que vous y pensiez."),
]

# Remplissez uniquement ce que vous maîtrisez : supprimez le reste.
COMPETENCES = [
    ("Web (front-end)", "layout",
     ["HTML5", "CSS3", "JavaScript ES6+", "TypeScript", "React", "Next.js", "Tailwind CSS", "Responsive design"]),
    ("Web (back-end)", "server",
     ["Python", "Flask", "Django", "FastAPI", "Node.js", "Express", "API REST", "Authentification JWT"]),
    ("Mobile", "phone",
     ["Android (Kotlin)", "Jetpack Compose", "iOS (Swift)", "SwiftUI", "Flutter (Dart)", "React Native",
      "Publication Play Store et App Store"]),
    ("Bases de données", "db",
     ["PostgreSQL", "MySQL", "MongoDB", "SQLite", "Firebase", "Redis", "Modélisation de données"]),
    ("DevOps et outils", "cloud",
     ["Git et GitHub", "Docker", "CI/CD", "Linux", "Nginx", "Render, Railway, Vercel", "HTTPS et sécurité"]),
    ("Ingénierie", "cog",
     ["Algorithmique", "Programmation orientée objet", "Architecture logicielle", "UML et conception",
      "Réseaux informatiques", "Tests et qualité", "Méthode Agile"]),
]

QUALITES = ["Résolution de problèmes", "Autonomie", "Communication claire", "Esprit d'équipe",
            "Rigueur", "Curiosité technique", "Respect des délais"]

# Les projets marqués "concept" affichent un badge « Projet type » : ils montrent ce que je sais
# construire. Remplacez-les par vos vraies réalisations (nom, texte, tech, lien) dès que possible.
PROJETS = [
    {"nom": "Ce portfolio", "concept": False, "icone": "sun",
     "texte": "Site responsive en Python et Flask, mode clair et sombre, SEO et partage WhatsApp, déployé en ligne.",
     "tech": ["Python", "Flask", "CSS", "JavaScript"], "lien": "#accueil"},
    {"nom": "Application de gestion de commerce", "concept": True, "icone": "cart",
     "texte": "Stock, ventes et rapports dans la poche du commerçant, utilisable même sans connexion.",
     "tech": ["Kotlin", "Swift", "Firebase"], "lien": ""},
    {"nom": "Plateforme de gestion scolaire", "concept": True, "icone": "cap",
     "texte": "Inscriptions, notes, bulletins et communication avec les parents, sur web et mobile.",
     "tech": ["React", "Django", "PostgreSQL"], "lien": ""},
    {"nom": "Paiement mobile intégré", "concept": True, "icone": "wallet",
     "texte": "Encaissement par mobile money dans une application, avec reçus et suivi des transactions.",
     "tech": ["API REST", "Flask", "Sécurité"], "lien": ""},
]

PROCESSUS = [
    ("Écoute", "On clarifie votre besoin, vos utilisateurs et vos priorités."),
    ("Conception", "Maquettes et architecture validées avant d'écrire le code."),
    ("Développement", "Livraisons régulières : vous voyez le produit avancer."),
    ("Mise en ligne", "Tests, déploiement et formation pour démarrer sereinement."),
    ("Suivi", "Maintenance et évolutions, tant que votre projet vit."),
]

# (période, titre, lieu, texte, points)
EXPERIENCES = [
    ("Aujourd'hui", "Développeur Full Stack Web et Mobile", "Indépendant, Kinshasa",
     "Conception et livraison de bout en bout d'applications pour des clients et des projets personnels.",
     ["Interfaces web et mobiles modernes", "API et bases de données sécurisées",
      "Déploiement en ligne et maintenance"]),
    ("Formation", "Ingénieur civil en génie informatique", "Faculté polytechnique, Kinshasa",
     "Formation d'ingénieur complète : génie logiciel, algorithmique, réseaux, bases de données et conception de systèmes.",
     ["Génie logiciel et architecture", "Réseaux et systèmes", "Gestion de projet et rigueur d'ingénieur"]),
]

LANGUES = ["Français (courant)", "Anglais (technique)", "Lingala (courant)"]
