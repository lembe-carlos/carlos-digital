# Guide de Démarrage Rapide ⚡

## 🚀 Démarrage en 3 Minutes

### Option 1 : Sans Installation
1. Télécharger le projet
2. Double-cliquer sur `index.html`
3. ✅ C'est tout !

### Option 2 : Avec Serveur Local
```bash
# Cloner le projet
git clone https://github.com/votre-username/carlos-shop.git
cd carlos-shop

# Lancer un serveur (choisir une méthode)
python -m http.server 8000
# OU
npx http-server
# OU
php -S localhost:8000

# Ouvrir dans le navigateur
http://localhost:8000
```

## 📂 Navigation du Site

### Pages Disponibles

#### 🏠 Accueil (`index.html`)
- Hero section avec présentation
- Catalogue produits
- Section formations
- Codes promo
- Système de réservation

#### 🛍️ Boutique (`shop.html`)
- Tous les produits
- Filtrage par catégorie
- Panier latéral
- Gestion des quantités

#### 💳 Paiement (`checkout.html`)
- Récapitulatif commande
- Informations client
- Choix du moyen de paiement
- Validation finale

#### 📦 Suivi Commandes (`suivi_commandes.html`)
- Liste des commandes
- Statut en temps réel
- Historique complet
- Factures

#### 👤 Connexion (`connexion.html`)
- Formulaire de connexion
- Récupération mot de passe
- Lien vers inscription

#### ✍️ Inscription (`inscription.html`)
- Création de compte
- Validation formulaire
- Conditions d'utilisation

#### ⚙️ Admin (`admin.html`)
- Tableau de bord
- Gestion produits
- Gestion formations
- Statistiques
- **Accès :** Connexion avec rôle admin

## 🎯 Fonctionnalités Clés

### 1. Système de Panier
```javascript
// Ajouter un produit
Cliquer sur "🛒 Ajouter au panier"

// Voir le panier
Cliquer sur l'icône panier (en haut à droite)

// Modifier la quantité
Utiliser les boutons + / - dans le panier

// Supprimer un produit
Cliquer sur l'icône 🗑️
```

### 2. Réservation de Produits
```javascript
// Réserver un produit
1. Cliquer sur "⏰ Réserver"
2. Choisir la durée (1h, 3h, 6h, 12h, 24h)
3. Confirmer

// Voir mes réservations
Cliquer sur le badge "Réservations" (bandeau jaune)

// Prolonger une réservation
Dans le panneau réservations > "⏱️ Prolonger"

// Payer une réservation
Dans le panneau réservations > "💳 Payer"
```

### 3. Codes Promo
```javascript
// Utiliser un code promo
1. Aller dans la section "Code Promo"
2. Entrer le code (ex: CARLOS10)
3. Cliquer "Appliquer"
4. La réduction s'applique automatiquement

// Codes disponibles (par défaut)
CARLOS10 → -10%
CARLOS20 → -20%
CARLOS25 → -25%
```

### 4. Multi-langue
```javascript
// Changer la langue
1. Cliquer sur le sélecteur de langue (en haut)
2. Choisir : Français / English / العربية
3. Le contenu se traduit instantanément
```

## 🎨 Personnalisation

### Changer les Couleurs
Éditer `css/style.css` (ou `css/index.css`) :
```css
:root {
  --accent: #VOTRE_COULEUR;      /* Couleur principale */
  --accent2: #VOTRE_COULEUR;     /* Couleur secondaire */
  /* ... */
}
```

### Ajouter des Produits
Éditer `js/index.js`, fonction `seedDB()` :
```javascript
await dbPut('products', {
  id: 99,
  name: {
    fr: "Nom du produit",
    en: "Product name",
    ar: "اسم المنتج"
  },
  category: {
    fr: "Catégorie",
    en: "Category",
    ar: "الفئة"
  },
  price: 1000,
  stock: 10,
  image: "URL_IMAGE",
  type: 'physical',
  desc: {
    fr: "Description...",
    en: "Description...",
    ar: "وصف..."
  }
});
```

### Modifier les Moyens de Paiement
Éditer `js/checkout.js` :
```javascript
const PAYMENT_METHODS = [
  { id: 'card', name: 'Carte Bancaire', icon: '💳' },
  { id: 'paypal', name: 'PayPal', icon: '🅿️' },
  // Ajouter les vôtres ici
];
```

## 🔧 Configuration Admin

### Accéder au Panel Admin
1. Aller sur `admin.html`
2. Se connecter avec :
   - Email : `admin@carlos.com`
   - Mot de passe : `admin123` (⚠️ à changer !)

### Fonctionnalités Admin
- ➕ Ajouter des produits/formations
- ✏️ Modifier les produits existants
- 🗑️ Supprimer des produits
- 📊 Voir les statistiques
- 📦 Gérer le stock

## 🐛 Résolution de Problèmes

### Le panier ne fonctionne pas
- Vérifier que JavaScript est activé
- Vider le cache du navigateur (Ctrl+Shift+Delete)
- Ouvrir la console (F12) et vérifier les erreurs

### Les images ne s'affichent pas
- Vérifier les URL des images
- Connexion Internet active
- Remplacer par des images locales (dossier `images/`)

### La langue ne change pas
- Vérifier que le sélecteur de langue est visible
- Rafraîchir la page
- Vérifier la console pour les erreurs

### Les données disparaissent
- IndexedDB est vidée en mode navigation privée
- Ne pas vider le cache du navigateur
- Utiliser un mode normal (pas incognito)

## 📱 Test Responsive

### Desktop
```
Largeur : 1920px
Navigateur : Chrome, Firefox, Edge, Safari
```

### Tablet
```
Largeur : 768px - 1024px
Tester : iPad, Android tablets
```

### Mobile
```
Largeur : 320px - 767px
Tester : iPhone, Android phones
Rotation : Portrait ET paysage
```

## 🚀 Prochaines Étapes

1. **Personnaliser** : Couleurs, images, contenu
2. **Tester** : Sur différents navigateurs et appareils
3. **Déployer** : Suivre le guide `DEPLOY.md`
4. **Partager** : Envoyer le lien à vos utilisateurs !

## 💡 Astuces

- **Ctrl+F5** : Rafraîchir en vidant le cache
- **F12** : Ouvrir les outils de développement
- **Ctrl+Shift+I** : Inspecteur d'éléments
- **Ctrl+Shift+M** : Mode responsive (Chrome)

## 📚 Documentation Complète

- `README.md` : Vue d'ensemble du projet
- `TECHNICAL.md` : Documentation technique
- `DEPLOY.md` : Guide de déploiement GitHub
- `CONTRIBUTING.md` : Guide pour contribuer
- `CHANGELOG.md` : Historique des versions

## 🆘 Besoin d'Aide ?

- 📧 Email : carlos.shop@gmail.com
- 💬 GitHub : [Créer une issue](https://github.com/votre-username/carlos-shop/issues)
- 📱 WhatsApp : +212 600 123 456

---

**Bon développement ! 🎉**
