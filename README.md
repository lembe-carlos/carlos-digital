# CARLOS SHOP 🛒

Boutique en ligne moderne pour pièces automobiles et formations avec système de réservation intelligent.

## 🌟 Fonctionnalités

- **Boutique Multi-produits** : Pièces automobiles, produits digitaux, formations
- **Système de Réservation** : Réservation temporaire de produits (1h à 24h)
- **Panier Intelligent** : Gestion avancée avec calcul automatique des frais
- **Multi-langues** : Français, English, العربية
- **Codes Promo** : Système de réduction intégré
- **Suivi des Commandes** : Interface de gestion des commandes
- **Panel Admin** : Gestion complète des produits et stocks
- **Base de Données IndexedDB** : Stockage local persistant

## 📁 Structure du Projet

```
carlos-shop/
├── index.html              # Page d'accueil
├── shop.html               # Page boutique
├── checkout.html           # Page paiement
├── suivi_commandes.html    # Suivi des commandes
├── connexion.html          # Page connexion
├── inscription.html        # Page inscription
├── admin.html              # Panel admin
├── css/
│   └── style.css           # Styles CSS principaux
├── js/
│   ├── index.js            # Script page d'accueil
│   ├── shop.js             # Script boutique
│   ├── checkout.js         # Script paiement
│   ├── auth.js             # Authentification
│   ├── admin.js            # Panel admin
│   └── tracking.js         # Suivi commandes
└── images/
    └── README.md           # Guide pour les images
```

## 🚀 Installation

1. **Cloner le repository**
   ```bash
   git clone https://github.com/votre-username/carlos-shop.git
   cd carlos-shop
   ```

2. **Ouvrir avec un serveur local**
   ```bash
   # Avec Python
   python -m http.server 8000
   
   # Avec Node.js
   npx http-server
   
   # Ou simplement ouvrir index.html dans votre navigateur
   ```

3. **Accéder à l'application**
   - Ouvrez `http://localhost:8000` dans votre navigateur
   - Ou double-cliquez sur `index.html`

## 💻 Technologies Utilisées

- **HTML5** : Structure sémantique
- **CSS3** : Design moderne avec variables CSS
- **JavaScript** : Logique client-side
- **IndexedDB** : Base de données navigateur
- **Google Fonts** : Rajdhani & Exo 2

## 🎨 Palette de Couleurs

```css
--primary: #0f172a
--accent: #00d4ff
--accent2: #7c3aed
--bg: #0a0e1a
--card-bg: #111827
--text: #e2e8f0
```

## 📱 Responsive Design

- ✅ Desktop (1920px+)
- ✅ Laptop (1024px - 1919px)
- ✅ Tablet (768px - 1023px)
- ✅ Mobile (320px - 767px)

## 🔐 Fonctionnalités Admin

Accès : `admin.html`

- Gestion des produits
- Gestion des formations
- Statistiques en temps réel
- Gestion du stock
- Visualisation des ventes

## 💳 Moyens de Paiement

- Carte bancaire
- PayPal
- Wave / Mobile Money
- Espèces à la livraison

## 🌍 Support Multi-langue

- 🇫🇷 Français
- 🇬🇧 English  
- 🇸🇦 العربية (RTL supporté)

## 📦 Système de Réservation

1. Choisir un produit
2. Sélectionner "Réserver"
3. Définir la durée (1h - 24h)
4. Confirmer depuis le panneau "Mes Réservations"
5. Option de prolongation disponible

## 🛠️ Configuration

### Personnalisation des Couleurs

Modifier les variables dans `css/style.css` :

```css
:root {
  --accent: #votre-couleur;
  /* ... */
}
```

### Ajout de Produits

Les produits sont stockés dans IndexedDB. Pour ajouter des produits initiaux, modifier la fonction `seedDB()` dans `js/index.js`.

## 📸 Images

Les images sont hébergées via URLs externes (Unsplash). Pour utiliser vos propres images :

1. Placer les images dans le dossier `images/`
2. Mettre à jour les URLs dans les données produits
3. Format recommandé : JPG/PNG, max 500KB par image

## 🐛 Bugs Connus

- La persistance des données dépend de l'IndexedDB du navigateur
- En mode incognito, les données sont supprimées à la fermeture

## 📝 License

Ce projet est sous licence MIT. Libre d'utilisation et de modification.

## 👤 Auteur

**CARLOS SHOP Team**
- Email: carlos.shop@gmail.com
- Téléphone: +212 600 123 456

## 🤝 Contribution

Les contributions sont les bienvenues ! 

1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📞 Support

Pour toute question ou problème :
- 📧 Email : carlos.shop@gmail.com
- 📱 WhatsApp : +212 600 123 456

---

⭐ Si ce projet vous plaît, n'hésitez pas à lui donner une étoile !
