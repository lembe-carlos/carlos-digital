# Structure du Projet 📁

```
carlos-shop/
│
├── 📄 Pages HTML (Frontend)
│   ├── index.html                 # Page d'accueil
│   ├── shop.html                  # Page boutique
│   ├── checkout.html              # Page paiement
│   ├── connexion.html             # Page connexion
│   ├── inscription.html           # Page inscription
│   ├── admin.html                 # Panel administrateur
│   └── suivi_commandes.html       # Suivi des commandes
│
├── 🎨 Styles CSS
│   ├── style.css                  # Styles globaux/communs
│   ├── index.css                  # Styles page accueil
│   ├── shop.css                   # Styles boutique
│   ├── checkout.css               # Styles paiement
│   ├── connexion.css              # Styles connexion
│   ├── inscription.css            # Styles inscription
│   ├── admin.css                  # Styles admin
│   └── suivi_commandes.css        # Styles suivi
│
├── ⚡ Scripts JavaScript
│   ├── index.js                   # Logique page accueil
│   ├── shop.js                    # Logique boutique
│   ├── checkout.js                # Logique paiement
│   ├── connexion.js               # Logique connexion
│   ├── inscription.js             # Logique inscription
│   ├── admin.js                   # Logique admin
│   └── suivi_commandes.js         # Logique suivi
│
├── 🖼️ Images (vos images ici)
│   └── README.md                  # Guide pour les images
│
├── 📚 Documentation
│   ├── README.md                  # Vue d'ensemble du projet
│   ├── QUICKSTART.md              # Guide de démarrage rapide
│   ├── DEPLOY.md                  # Guide de déploiement GitHub
│   ├── TECHNICAL.md               # Documentation technique
│   ├── CONTRIBUTING.md            # Guide de contribution
│   ├── CHANGELOG.md               # Historique des versions
│   ├── ROADMAP.md                 # Feuille de route
│   └── LICENSE                    # Licence MIT
│
├── ⚙️ Configuration
│   ├── .gitignore                 # Fichiers à ignorer par Git
│   ├── package.json               # Configuration npm
│   ├── extract_assets.py          # Script d'extraction CSS/JS
│   │
│   ├── .github/
│   │   └── workflows/
│   │       └── deploy.yml         # GitHub Actions CI/CD
│   │
│   └── .vscode/
│       ├── extensions.json        # Extensions VS Code recommandées
│       └── settings.json          # Paramètres VS Code
│
└── 📊 Statistiques
    ├── 7 pages HTML
    ├── 8 fichiers CSS
    ├── 7 fichiers JavaScript
    ├── 8 fichiers documentation
    └── 1 dossier images (à remplir)
```

## 📊 Statistiques du Projet

### Fichiers

| Type | Nombre | Taille Totale |
|------|--------|---------------|
| HTML | 7 | ~100 KB |
| CSS | 8 | ~80 KB |
| JS | 7 | ~150 KB |
| MD | 8 | ~50 KB |
| Config | 5 | ~5 KB |
| **Total** | **35** | **~385 KB** |

### Lignes de Code (Estimation)

| Langage | Lignes |
|---------|--------|
| HTML | ~3,000 |
| CSS | ~2,500 |
| JavaScript | ~4,000 |
| Markdown | ~1,500 |
| **Total** | **~11,000** |

## 🗂️ Organisation par Fonctionnalité

### Frontend (Client-side)
```
Pages publiques:
├── index.html + index.css + index.js
├── shop.html + shop.css + shop.js
└── checkout.html + checkout.css + checkout.js

Authentification:
├── connexion.html + connexion.css + connexion.js
└── inscription.html + inscription.css + inscription.js

Utilisateur:
└── suivi_commandes.html + suivi_commandes.css + suivi_commandes.js

Administration:
└── admin.html + admin.css + admin.js
```

### Documentation
```
Pour utilisateurs:
├── README.md (aperçu général)
├── QUICKSTART.md (démarrage rapide)
└── DEPLOY.md (déploiement)

Pour développeurs:
├── TECHNICAL.md (documentation technique)
├── CONTRIBUTING.md (contribution)
├── CHANGELOG.md (versions)
└── ROADMAP.md (feuille de route)
```

### Configuration
```
Git & GitHub:
├── .gitignore
└── .github/workflows/deploy.yml

Développement:
├── package.json
├── extract_assets.py
└── .vscode/

Licence:
└── LICENSE
```

## 🎯 Points d'Entrée

### Pour les Utilisateurs

| Entrée | Description | Fichier |
|--------|-------------|---------|
| 🏠 Accueil | Page principale | `index.html` |
| 🛍️ Boutique | Catalogue produits | `shop.html` |
| 👤 Connexion | Se connecter | `connexion.html` |
| ✍️ Inscription | Créer un compte | `inscription.html` |

### Pour les Administrateurs

| Entrée | Description | Fichier |
|--------|-------------|---------|
| ⚙️ Admin | Panel admin | `admin.html` |

### Pour les Développeurs

| Entrée | Description | Fichier |
|--------|-------------|---------|
| 📖 Démarrage | Guide rapide | `QUICKSTART.md` |
| 🔧 Technique | Documentation | `TECHNICAL.md` |
| 🚀 Déploiement | GitHub Pages | `DEPLOY.md` |

## 🔄 Flux de Navigation

```
                    index.html (Accueil)
                          |
        +-----------------+------------------+
        |                 |                  |
    shop.html        connexion.html    inscription.html
        |                 |                  |
        |                 +------------------+
        |                          |
    checkout.html          suivi_commandes.html
                                   |
                              admin.html
```

## 📦 Dépendances Externes

### CDN (chargées via Internet)

| Service | Usage | URL |
|---------|-------|-----|
| Google Fonts | Typography | fonts.googleapis.com |
| Unsplash | Images produits (temporaire) | images.unsplash.com |

### Aucune Dépendance npm/node_modules
✅ Projet **100% autonome** - fonctionne sans installation !

## 🎨 Assets

### Fonts
- **Rajdhani** (700) - Titres, logos
- **Exo 2** (300, 400, 600, 700) - Corps de texte

### Images (à fournir)
```
images/
├── logo.svg (42x42px)
├── products/
│   ├── product-1.jpg (400x400px)
│   ├── product-2.jpg
│   └── ...
├── banners/
│   ├── hero.jpg (1920x600px)
│   └── promo.jpg
└── icons/
    ├── cart.svg
    ├── user.svg
    └── ...
```

## 🛠️ Scripts Utilitaires

### extract_assets.py
```bash
# Extraire CSS et JS des fichiers HTML
python3 extract_assets.py
```

### NPM Scripts (package.json)
```bash
# Lancer serveur local
npm start

# Serveur avec hot-reload
npm run dev

# Extraire assets
npm run extract
```

## 📏 Standards de Code

### HTML
- ✅ HTML5 sémantique
- ✅ Validation W3C
- ✅ Attributs en minuscules
- ✅ Indentation 2 espaces

### CSS
- ✅ Variables CSS (custom properties)
- ✅ Mobile-first
- ✅ BEM-like naming
- ✅ Indentation 2 espaces

### JavaScript
- ✅ ES6+ (const/let, arrow functions)
- ✅ Async/await
- ✅ IndexedDB pour stockage
- ✅ Indentation 2 espaces

## 🔍 Recherche Rapide

### Trouver un fichier
```bash
# Tous les HTML
ls *.html

# Tous les CSS
ls css/*.css

# Tous les JS
ls js/*.js

# Documentation
ls *.md
```

### Rechercher dans le code
```bash
# Rechercher "function" dans tous les JS
grep -r "function" js/

# Rechercher ".card" dans tous les CSS
grep -r ".card" css/

# Compter les lignes de code
find . -name "*.js" | xargs wc -l
```

## 📌 Fichiers Importants

| Priorité | Fichier | Description |
|----------|---------|-------------|
| 🔴 Critique | index.html | Page d'accueil (point d'entrée) |
| 🔴 Critique | index.js | Logique principale |
| 🔴 Critique | style.css | Styles globaux |
| 🟡 Important | README.md | Documentation principale |
| 🟡 Important | QUICKSTART.md | Guide démarrage |
| 🟢 Utile | TECHNICAL.md | Doc technique |
| 🟢 Utile | .gitignore | Configuration Git |

---

**Dernière mise à jour : 11 février 2024**
