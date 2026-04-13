# Documentation Technique 📚

## 🏗️ Architecture

### Structure du Projet

```
carlos-shop/
├── 📄 Pages HTML
│   ├── index.html              # Accueil
│   ├── shop.html               # Boutique
│   ├── checkout.html           # Paiement
│   ├── connexion.html          # Connexion
│   ├── inscription.html        # Inscription
│   ├── admin.html              # Admin
│   └── suivi_commandes.html    # Suivi
├── 🎨 CSS
│   ├── style.css               # Styles globaux
│   ├── index.css               # Styles page accueil
│   ├── shop.css                # Styles boutique
│   ├── checkout.css            # Styles paiement
│   ├── connexion.css           # Styles connexion
│   ├── inscription.css         # Styles inscription
│   ├── admin.css               # Styles admin
│   └── suivi_commandes.css     # Styles suivi
├── ⚡ JavaScript
│   ├── index.js                # Logique accueil
│   ├── shop.js                 # Logique boutique
│   ├── checkout.js             # Logique paiement
│   ├── connexion.js            # Logique connexion
│   ├── inscription.js          # Logique inscription
│   ├── admin.js                # Logique admin
│   └── suivi_commandes.js      # Logique suivi
└── 🖼️ Images
    └── (vos images ici)
```

## 💾 Base de Données (IndexedDB)

### Schéma

#### Store: `products`
```javascript
{
  id: Number,           // ID unique
  name: {               // Nom multi-langue
    fr: String,
    en: String,
    ar: String
  },
  category: {           // Catégorie
    fr: String,
    en: String,
    ar: String
  },
  price: Number,        // Prix en FCFA
  stock: Number,        // Quantité en stock
  image: String,        // URL de l'image
  type: String,         // 'physical' | 'digital'
  desc: {               // Description
    fr: String,
    en: String,
    ar: String
  },
  badge: String,        // 'new' | 'promo' | 'best' | null
  discount: Number      // Pourcentage de réduction (0-100)
}
```

#### Store: `training`
```javascript
{
  id: Number,
  name: { fr, en, ar },
  category: { fr, en, ar },
  price: Number,
  duration: { fr, en, ar },
  level: { fr, en, ar },
  image: String,
  desc: { fr, en, ar },
  modules: Number,
  students: Number,
  rating: Number
}
```

#### Store: `cart`
```javascript
{
  id: Number,           // ID du produit
  quantity: Number,     // Quantité
  timestamp: Number     // Date d'ajout
}
```

#### Store: `reservations`
```javascript
{
  id: String,           // UUID
  productId: Number,
  type: String,         // 'product' | 'training'
  status: String,       // 'active' | 'paid' | 'expired' | 'cancelled'
  duration: Number,     // Durée en ms
  createdAt: Number,    // Timestamp
  expiresAt: Number,    // Timestamp
  payMethod: String,    // 'card' | 'paypal' | 'wave' | 'cash' | null
  amount: Number        // Montant
}
```

#### Store: `orders`
```javascript
{
  id: String,           // ID unique
  items: Array,         // Produits commandés
  total: Number,        // Total
  status: String,       // 'pending' | 'processing' | 'shipped' | 'delivered'
  createdAt: Number,    // Timestamp
  customer: Object,     // Infos client
  shipping: Object,     // Infos livraison
  payment: Object       // Infos paiement
}
```

#### Store: `promos`
```javascript
{
  code: String,         // Code promo
  discount: Number,     // Pourcentage (0-100)
  active: Boolean       // Actif ou non
}
```

#### Store: `users`
```javascript
{
  id: Number,
  email: String,
  password: String,     // À hasher côté serveur !
  firstName: String,
  lastName: String,
  role: String,         // 'user' | 'admin'
  createdAt: Number
}
```

## 🔧 Fonctions Principales

### Gestion du Panier

```javascript
// Ajouter au panier
async function addToCart(productId, quantity = 1)

// Retirer du panier
async function removeFromCart(productId)

// Mettre à jour quantité
async function updateCartQuantity(productId, newQuantity)

// Vider le panier
async function clearCart()

// Calculer le total
function calculateCartTotal()
```

### Système de Réservation

```javascript
// Créer une réservation
async function createReservation(productId, type, duration)

// Prolonger une réservation
async function extendReservation(reservationId, additionalTime)

// Annuler une réservation
async function cancelReservation(reservationId)

// Confirmer le paiement
async function confirmReservationPayment(reservationId, payMethod)
```

### Gestion des Produits (Admin)

```javascript
// Ajouter un produit
async function addProduct(productData)

// Modifier un produit
async function updateProduct(id, productData)

// Supprimer un produit
async function deleteProduct(id)

// Mettre à jour le stock
async function updateStock(id, newStock)
```

### Codes Promo

```javascript
// Appliquer un code promo
function applyPromoCode(code)

// Valider un code
function validatePromoCode(code)

// Calculer la réduction
function calculateDiscount(total, promoCode)
```

### Internationalisation

```javascript
// Changer la langue
function changeLanguage(lang) // 'fr' | 'en' | 'ar'

// Obtenir une traduction
function t(key, lang = currentLang)

// Appliquer les traductions
function applyI18n()
```

## 🎨 Variables CSS

### Couleurs

```css
--primary: #0f172a      /* Bleu foncé primaire */
--accent: #00d4ff       /* Cyan accent */
--accent2: #7c3aed      /* Violet accent */
--accent-gold: #f59e0b  /* Or accent */
--bg: #0a0e1a          /* Fond principal */
--card-bg: #111827     /* Fond des cartes */
--card-border: #1e293b /* Bordure des cartes */
--text: #e2e8f0        /* Texte principal */
--text-muted: #64748b  /* Texte secondaire */
--red: #ef4444         /* Rouge (erreurs) */
--green: #22c55e       /* Vert (succès) */
--orange: #f59e0b      /* Orange (avertissements) */
--blue: #3b82f6        /* Bleu (infos) */
```

### Espacements

```css
--radius: 12px          /* Rayon de bordure par défaut */
--shadow: 0 4px 30px rgba(0,212,255,0.08) /* Ombre */
```

## 📱 Breakpoints Responsive

```css
/* Mobile */
@media (max-width: 767px)

/* Tablet */
@media (min-width: 768px) and (max-width: 1023px)

/* Desktop */
@media (min-width: 1024px)
```

## 🔐 Sécurité

### Validation Côté Client

```javascript
// Email
const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

// Téléphone (format international)
const phoneRegex = /^\+?[1-9]\d{1,14}$/

// Code promo (alphanumérique, 4-20 caractères)
const promoRegex = /^[A-Z0-9]{4,20}$/
```

### Recommandations

⚠️ **Important** : Le code actuel est côté client uniquement.
Pour la production, implémenter :

- ✅ Backend API (Node.js, Python, PHP, etc.)
- ✅ Base de données serveur (PostgreSQL, MySQL, MongoDB)
- ✅ Authentification JWT ou sessions
- ✅ Hashage des mots de passe (bcrypt, argon2)
- ✅ Protection CSRF
- ✅ Rate limiting
- ✅ Validation serveur
- ✅ HTTPS obligatoire
- ✅ Sanitization des entrées

## 🚀 Performance

### Optimisations Appliquées

- Lazy loading des images
- Minification CSS/JS (à faire en prod)
- Utilisation de variables CSS
- Event delegation
- Debouncing des recherches
- IndexedDB pour cache local

### Recommandations

```javascript
// Debounce pour recherche
function debounce(func, wait) {
  let timeout;
  return function(...args) {
    clearTimeout(timeout);
    timeout = setTimeout(() => func.apply(this, args), wait);
  };
}

// Lazy loading images
<img loading="lazy" src="image.jpg" alt="...">

// Intersection Observer
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      // Charger le contenu
    }
  });
});
```

## 🧪 Tests

### Tests Manuels Recommandés

- [ ] Navigation entre pages
- [ ] Ajout/retrait produits du panier
- [ ] Calcul des totaux
- [ ] Application codes promo
- [ ] Système de réservation
- [ ] Changement de langue
- [ ] Responsive (mobile, tablet, desktop)
- [ ] Navigateurs (Chrome, Firefox, Safari, Edge)
- [ ] Mode incognito
- [ ] Performance (PageSpeed Insights)

### Tests Automatisés (À Implémenter)

```javascript
// Exemple avec Jest
describe('Cart', () => {
  test('should add product to cart', () => {
    const cart = new Cart();
    cart.addItem({ id: 1, price: 100 });
    expect(cart.items.length).toBe(1);
  });
  
  test('should calculate total correctly', () => {
    const cart = new Cart();
    cart.addItem({ id: 1, price: 100, quantity: 2 });
    expect(cart.total).toBe(200);
  });
});
```

## 📊 Monitoring (Production)

### Google Analytics

```html
<!-- Global site tag (gtag.js) - Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_MEASUREMENT_ID');
</script>
```

### Suivi d'Erreurs

```javascript
window.addEventListener('error', (event) => {
  // Envoyer à un service de monitoring
  console.error('Error:', event.error);
});

window.addEventListener('unhandledrejection', (event) => {
  console.error('Unhandled promise rejection:', event.reason);
});
```

## 🔄 API Backend (À Implémenter)

### Endpoints Recommandés

```
GET    /api/products              # Liste des produits
GET    /api/products/:id          # Détail produit
POST   /api/products              # Créer produit (admin)
PUT    /api/products/:id          # Modifier produit (admin)
DELETE /api/products/:id          # Supprimer produit (admin)

GET    /api/cart                  # Panier utilisateur
POST   /api/cart/add              # Ajouter au panier
PUT    /api/cart/update           # Mettre à jour panier
DELETE /api/cart/clear            # Vider panier

POST   /api/orders                # Créer commande
GET    /api/orders                # Liste commandes
GET    /api/orders/:id            # Détail commande

POST   /api/auth/register         # Inscription
POST   /api/auth/login            # Connexion
POST   /api/auth/logout           # Déconnexion
GET    /api/auth/me               # Utilisateur actuel

POST   /api/reservations          # Créer réservation
PUT    /api/reservations/:id      # Modifier réservation
DELETE /api/reservations/:id      # Annuler réservation

POST   /api/promo/validate        # Valider code promo
```

## 📞 Support

Pour questions techniques :
- 📧 Email : carlos.shop@gmail.com
- 💬 GitHub Issues : [Créer une issue](https://github.com/votre-username/carlos-shop/issues)

---

Dernière mise à jour : 11 février 2024
