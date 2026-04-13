# Guide de Déploiement GitHub 🚀

## 📋 Prérequis

- Compte GitHub
- Git installé sur votre machine
- Projet CARLOS SHOP téléchargé

## 🔧 Étapes de Déploiement

### 1. Créer un Repository GitHub

1. Aller sur [GitHub](https://github.com)
2. Cliquer sur **New repository**
3. Nommer le repository : `carlos-shop`
4. Choisir **Public** ou **Private**
5. Ne pas initialiser avec README (on a déjà le nôtre)
6. Cliquer sur **Create repository**

### 2. Initialiser Git Localement

```bash
# Naviguer dans le dossier du projet
cd carlos-shop

# Initialiser git
git init

# Ajouter tous les fichiers
git add .

# Faire le premier commit
git commit -m "Initial commit: CARLOS SHOP"

# Ajouter le remote (remplacer USERNAME par votre nom d'utilisateur GitHub)
git remote add origin https://github.com/USERNAME/carlos-shop.git

# Pousser vers GitHub
git branch -M main
git push -u origin main
```

### 3. Activer GitHub Pages

1. Aller dans votre repository sur GitHub
2. Cliquer sur **Settings** (Paramètres)
3. Dans le menu latéral, cliquer sur **Pages**
4. Sous **Source**, sélectionner :
   - Branch: `main`
   - Folder: `/ (root)`
5. Cliquer sur **Save**

⏰ **Attendre 2-5 minutes** que le site soit déployé

### 4. Accéder au Site

Votre site sera disponible à :
```
https://USERNAME.github.io/carlos-shop/
```

Remplacer `USERNAME` par votre nom d'utilisateur GitHub.

## 🔄 Mises à Jour

Pour mettre à jour le site après modification :

```bash
# Ajouter les modifications
git add .

# Commit avec message descriptif
git commit -m "Description des changements"

# Pousser vers GitHub
git push
```

Les changements seront visibles sous 1-2 minutes.

## 🎯 Configuration Personnalisée

### Domaine Personnalisé

1. Dans **Settings > Pages**
2. Sous **Custom domain**, entrer votre domaine
3. Cocher **Enforce HTTPS**
4. Configurer les DNS chez votre registraire :
   ```
   Type: A
   Name: @
   Value: 185.199.108.153
          185.199.109.153
          185.199.110.153
          185.199.111.153
   ```

### Variables d'Environnement

Pour des clés API ou configurations :

1. Créer un fichier `config.js` :
   ```javascript
   const CONFIG = {
     apiKey: 'votre-clé-api',
     baseUrl: 'https://votre-api.com'
   };
   ```

2. Ajouter `config.js` au `.gitignore`

3. Créer `config.example.js` avec des valeurs factices :
   ```javascript
   const CONFIG = {
     apiKey: 'YOUR_API_KEY_HERE',
     baseUrl: 'YOUR_BASE_URL_HERE'
   };
   ```

## 📊 Commandes Git Utiles

```bash
# Vérifier le statut
git status

# Voir l'historique
git log --oneline

# Créer une nouvelle branche
git checkout -b nom-branche

# Revenir à main
git checkout main

# Fusionner une branche
git merge nom-branche

# Annuler le dernier commit (garder les modifications)
git reset --soft HEAD~1

# Voir les différences
git diff
```

## 🐛 Résolution de Problèmes

### Le site ne s'affiche pas

1. Vérifier que GitHub Pages est activé
2. Vérifier que `index.html` est à la racine
3. Attendre quelques minutes après le push
4. Vider le cache du navigateur (Ctrl+F5)

### Erreur 404 sur les pages

1. Vérifier les chemins dans les liens HTML :
   ```html
   <!-- Mauvais -->
   <a href="/shop.html">Shop</a>
   
   <!-- Bon -->
   <a href="shop.html">Shop</a>
   ```

### Images ne s'affichent pas

1. Vérifier les chemins :
   ```javascript
   // Mauvais
   image: "/images/product.jpg"
   
   // Bon
   image: "images/product.jpg"
   ```

### CSS/JS ne se charge pas

1. Vérifier les chemins dans les fichiers HTML :
   ```html
   <link rel="stylesheet" href="css/index.css"/>
   <script src="js/index.js"></script>
   ```

## 📱 Test en Local

Avant de déployer, tester localement :

```bash
# Avec Python
python -m http.server 8000

# Avec Node.js/npx
npx http-server

# Avec PHP
php -S localhost:8000
```

Puis ouvrir `http://localhost:8000` dans le navigateur.

## 🔒 Sécurité

- Ne jamais commiter de clés API réelles
- Utiliser HTTPS (activé par défaut sur GitHub Pages)
- Valider les entrées utilisateur côté client ET serveur
- Ne pas stocker de données sensibles dans le localStorage

## 📈 Analytics (Optionnel)

Pour suivre les visiteurs, ajouter Google Analytics :

1. Créer un compte sur [Google Analytics](https://analytics.google.com)
2. Obtenir le code de suivi
3. Ajouter dans `index.html` avant `</head>` :
   ```html
   <!-- Google Analytics -->
   <script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
   <script>
     window.dataLayer = window.dataLayer || [];
     function gtag(){dataLayer.push(arguments);}
     gtag('js', new Date());
     gtag('config', 'GA_MEASUREMENT_ID');
   </script>
   ```

## ✅ Checklist de Déploiement

- [ ] Tous les fichiers sont committés
- [ ] Les chemins sont relatifs (pas absolus)
- [ ] Les images sont optimisées (<500KB chacune)
- [ ] Le site fonctionne en local
- [ ] README.md est à jour
- [ ] .gitignore configure correctement
- [ ] Pas de données sensibles dans le code
- [ ] GitHub Pages est activé
- [ ] Le site est accessible via l'URL GitHub Pages

## 🎉 Félicitations !

Votre site CARLOS SHOP est maintenant en ligne ! 🚀

---

**Besoin d'aide ?** Consultez la [documentation GitHub Pages](https://docs.github.com/pages)
