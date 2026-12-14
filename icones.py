"""
BIBLIOTHÈQUE D'ICÔNES DU SITE.

Dans contenu.py, chaque service, compétence ou atout porte un nom d'icône (ex. "shield").
Pour changer une icône : remplacez le nom dans contenu.py par un nom de la liste ci-dessous.
Pour en ajouter une : ajoutez une ligne dans ICONES (tracé SVG sur une grille 24x24, trait de 1.7).
Inspiration de tracés : https://lucide.dev (copiez le contenu entre <svg> et </svg>).
"""
from markupsafe import Markup

ICONES = {
    # --- développement
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>',
    "phone": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
    "code": '<path d="m8.5 7-5 5 5 5M15.5 7l5 5-5 5M13.5 5l-3 14"/>',
    "layout": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18M9 9v11"/>',
    "terminal": '<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="m7 10 3 2.5L7 15M12.5 15H17"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5zM3 12.5l9 5 9-5M3 16.5l9 5 9-5"/>',
    # --- serveur, données, cloud
    "server": '<rect x="3" y="4" width="18" height="6.5" rx="2"/><rect x="3" y="13.5" width="18" height="6.5" rx="2"/><path d="M7 7.2h.01M7 16.8h.01"/>',
    "db": '<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v6c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>',
    "cloud": '<path d="M7 18a4.5 4.5 0 0 1-.5-9A6 6 0 0 1 18 9.5 4 4 0 0 1 17.5 18z"/>',
    "rocket": '<path d="M12 15l-3-3a22 22 0 0 1 2-4 12 12 0 0 1 10-5c0 3-1 7.5-5 10a22 22 0 0 1-4 2zM9 12H4s.5-3 2-4c1.6-.9 5 0 5 0M12 15v5s3-.5 4-2c.9-1.6 0-5 0-5M5 15c-1.5 1.3-2 5-2 5s3.7-.5 5-2"/>',
    # --- sécurité et réseaux
    "shield": '<path d="M12 3 4.5 6v5.5c0 4.6 3.1 8.1 7.5 9.5 4.4-1.4 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
    "lock": '<rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5M12 14.5v2.5"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="m11 12 8-8M16 7l2.5 2.5M14 9l2 2"/>',
    "bug": '<rect x="8" y="8" width="8" height="11" rx="4"/><path d="M9 8a3 3 0 0 1 6 0M4 12h4M16 12h4M5 18l3-2M19 18l-3-2M5 6l3 2M19 6l-3 2M12 8v11"/>',
    "eye": '<path d="M2 12s3.5-6.5 10-6.5S22 12 22 12s-3.5 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "network": '<rect x="9" y="3" width="6" height="5" rx="1.2"/><rect x="3" y="16" width="6" height="5" rx="1.2"/><rect x="15" y="16" width="6" height="5" rx="1.2"/><path d="M12 8v4M6 16v-4h12v4"/>',
    "wifi": '<path d="M2.5 9a14 14 0 0 1 19 0M5.5 12.5a9.5 9.5 0 0 1 13 0M8.7 16a5 5 0 0 1 6.6 0"/><circle cx="12" cy="19.3" r=".9" fill="currentColor"/>',
    "refresh": '<path d="M20 11a8 8 0 0 0-14-4.5L4 9M4 4v5h5M4 13a8 8 0 0 0 14 4.5l2-2.5M20 20v-5h-5"/>',
    # --- ingénierie, divers
    "cog": '<circle cx="12" cy="12" r="3"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4.5 20c.6-4 3.7-6 7.5-6s6.9 2 7.5 6"/>',
    "life": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="m5.6 5.6 3.9 3.9M14.5 14.5l3.9 3.9M18.4 5.6l-3.9 3.9M9.5 14.5l-3.9 3.9"/>',
    "chart": '<path d="M4 20V4M4 20h16M8 16v-4M12 16V8M16 16v-6"/>',
    "cart": '<path d="M3 4h2.5l2 11h10.5l2-8H7"/><circle cx="9" cy="19.5" r="1.3"/><circle cx="17" cy="19.5" r="1.3"/>',
    "cap": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11.5V16c3 2.5 9 2.5 12 0v-4.5M22 9v5"/>',
    "wallet": '<path d="M3 7a2 2 0 0 1 2-2h13v4"/><rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M16 13.5h2"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/>',
    # --- contact et interface
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m3.5 7 8.5 6 8.5-6"/>',
    "call": '<path d="M5 3.5h3.5l1.5 4-2 1.5a11 11 0 0 0 5.5 5.5l1.5-2 4 1.5V17a2.5 2.5 0 0 1-2.5 2.5A15.5 15.5 0 0 1 2.5 6 2.5 2.5 0 0 1 5 3.5z"/>',
    "pin": '<path d="M12 21s7-6.1 7-11.5A7 7 0 0 0 5 9.5C5 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "whatsapp": '<path d="M20 12a8 8 0 0 1-11.8 7L4 20l1.1-4A8 8 0 1 1 20 12z"/><path d="M9 9.5c.2 2.5 2.5 4.8 5.5 5.5l1.2-1.3-1.8-1-1 .7c-.8-.4-1.5-1.1-1.9-1.9l.7-1-1-1.8z"/>',
    "github": '<path d="M9 19c-4.5 1.5-4.5-2.5-6.5-3m13 5v-3.5a3 3 0 0 0-.8-2.3c2.8-.3 5.800-1.4 5.800-6.200a4.800 4.800 0 0 0-1.300-3.300 4.500 4.500 0 0 0-.1-3.300s-1.100-.3-3.500 1.300a12 12 0 0 0-6.200 0C6.500 2.700 5.400 3 5.400 3a4.500 4.500 0 0 0-.1 3.300A4.800 4.800 0 0 0 4 9.600c0 4.800 3 5.900 5.800 6.200a3 3 0 0 0-.8 2.300V21"/>',
    "linkedin": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10.5V16M8 7.5v.01M12 16v-5.500M12 13c0-1.700 1-2.700 2.500-2.700S17 11.300 17 13v3"/>',
    "facebook": '<path d="M15 3h-2.5A3.500 3.500 0 0 0 9 6.500V9H6.500v3.500H9V21h3.500v-8.500H15L15.500 9h-3V6.800c0-.5.300-.8.800-.8H15z"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.500"/>',
    "android": '<path d="M5.500 14a6.500 6.500 0 0 1 13 0zM8 5.500l1.500 2.200M16 5.500l-1.500 2.200M9.500 11h.01M14.500 11h.01"/><path d="M5.500 14v4.500A1.500 1.500 0 0 0 7 20h10a1.500 1.500 0 0 0 1.500-1.500V14"/>',
    "apple": '<path d="M12 7.500c-1.200-1-3.800-1.300-5.300.8-1.700 2.300-1 6.400 1.100 8.900.9 1 1.900 1.800 2.900 1.300.7-.3 1.200-.3 1.900 0 1 .5 2-.3 2.900-1.300 1.100-1.300 1.600-2.500 1.900-3.300-2.200-1-2.600-4.400-.4-5.900-1.100-1.300-2.400-1.700-3.200-1.700-.6 0-1.300.3-1.800 1.200z"/><path d="M14.500 3c0 1.700-1.100 3.200-2.800 3.500 0-1.800 1.100-3.300 2.800-3.500z"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "down": '<path d="M12 4v13M6 12l6 6 6-6M5 21h14"/>',
    "ext": '<path d="M7 17 17 7M8 7h9v9"/>',
}


def icone(nom, classe="ico"):
    """Retourne le SVG de l'icône `nom` (icône « code » si le nom est inconnu)."""
    corps = ICONES.get(nom, ICONES["code"])
    return Markup(
        f'<svg class="{classe}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{corps}</svg>')