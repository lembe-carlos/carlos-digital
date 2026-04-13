# Guide de Contribution 🤝

Merci de votre intérêt pour contribuer à CARLOS SHOP ! Voici comment vous pouvez participer.

## 🌟 Types de Contributions

- 🐛 Corrections de bugs
- ✨ Nouvelles fonctionnalités
- 📝 Amélioration de la documentation
- 🎨 Améliorations UI/UX
- 🌍 Traductions
- ⚡ Optimisations de performance

## 📋 Avant de Commencer

1. Vérifier les [Issues existantes](https://github.com/votre-username/carlos-shop/issues)
2. Créer une issue pour les nouvelles fonctionnalités
3. Attendre l'approbation avant de commencer

## 🔧 Configuration de l'Environnement

```bash
# Forker le repository sur GitHub

# Cloner votre fork
git clone https://github.com/VOTRE-USERNAME/carlos-shop.git
cd carlos-shop

# Ajouter le repository original comme remote
git remote add upstream https://github.com/USERNAME-ORIGINAL/carlos-shop.git

# Créer une branche pour votre contribution
git checkout -b feature/ma-super-feature
```

## 📝 Standards de Code

### HTML
- Indentation : 2 espaces
- Balises en minuscules
- Attributs entre guillemets doubles
- Structure sémantique

```html
<!-- Bon -->
<section class="products">
  <article class="product-card">
    <h2>Titre</h2>
  </article>
</section>

<!-- Mauvais -->
<div class='products'>
<DIV CLASS=product-card>
<H2>Titre</H2>
</DIV>
</div>
```

### CSS
- Utiliser les variables CSS
- Ordre alphabétique des propriétés
- Mobile-first pour le responsive

```css
/* Bon */
.button {
  background: var(--accent);
  border-radius: 8px;
  color: white;
  padding: 12px 24px;
}

/* Mauvais */
.button {
  padding: 12px 24px;
  color: white;
  background: #00d4ff;
  border-radius: 8px;
}
```

### JavaScript
- Utiliser const/let (pas var)
- Noms de variables descriptifs
- Commenter le code complexe
- Fonctions pures quand possible

```javascript
// Bon
const calculateTotal = (items) => {
  return items.reduce((sum, item) => sum + item.price, 0);
};

// Mauvais
function calc(a) {
  var t = 0;
  for(var i=0; i<a.length; i++) {
    t = t + a[i].price;
  }
  return t;
}
```

## 🧪 Tests

Avant de soumettre :

1. Tester sur différents navigateurs :
   - Chrome/Edge
   - Firefox
   - Safari (si possible)

2. Tester le responsive :
   - Mobile (320px - 767px)
   - Tablet (768px - 1023px)
   - Desktop (1024px+)

3. Vérifier :
   - Aucune erreur console
   - Toutes les fonctionnalités marchent
   - Performance acceptable

## 📤 Soumettre une Pull Request

1. **Commit** vos changements :
   ```bash
   git add .
   git commit -m "feat: ajouter fonctionnalité X"
   ```

2. **Push** vers votre fork :
   ```bash
   git push origin feature/ma-super-feature
   ```

3. **Créer une Pull Request** sur GitHub :
   - Titre clair et descriptif
   - Description détaillée des changements
   - Screenshots si UI/UX
   - Référencer l'issue (si applicable)

### Format du Titre de Commit

Utiliser le format conventional commits :

```
type(scope): description courte

[corps optionnel]

[footer optionnel]
```

Types :
- `feat`: Nouvelle fonctionnalité
- `fix`: Correction de bug
- `docs`: Documentation
- `style`: Formatage (pas de changement de code)
- `refactor`: Refactoring
- `perf`: Amélioration de performance
- `test`: Ajout/modification de tests
- `chore`: Tâches de maintenance

Exemples :
```
feat(cart): ajouter bouton vider le panier
fix(auth): corriger validation email
docs(readme): mettre à jour instructions d'installation
style(css): formater selon les standards
refactor(checkout): simplifier la logique de paiement
```

## 🔍 Revue de Code

Votre PR sera revue par les mainteneurs. Soyez prêt à :
- Répondre aux questions
- Faire des modifications
- Expliquer vos choix

## 🌍 Ajouter une Traduction

1. Éditer le fichier concerné (ex: `js/index.js`)
2. Trouver l'objet `I18N`
3. Ajouter votre langue :

```javascript
const I18N = {
  fr: { welcome: "Bienvenue" },
  en: { welcome: "Welcome" },
  es: { welcome: "Bienvenido" }, // Nouvelle langue
  // ...
};
```

## 🐛 Signaler un Bug

Créer une issue avec :
- Titre clair
- Description détaillée
- Étapes pour reproduire
- Comportement attendu vs réel
- Screenshots si pertinent
- Navigateur/OS utilisé

Template :
```markdown
## Description
Le panier ne se met pas à jour après ajout d'un produit

## Étapes pour reproduire
1. Aller sur la page boutique
2. Cliquer sur "Ajouter au panier"
3. Observer le compteur du panier

## Comportement attendu
Le compteur devrait augmenter de 1

## Comportement actuel
Le compteur reste à 0

## Environnement
- Navigateur : Chrome 120
- OS : Windows 11
- URL : https://exemple.com/shop.html
```

## ✨ Proposer une Fonctionnalité

Créer une issue avec :
- Titre descriptif
- Problème à résoudre
- Solution proposée
- Alternatives considérées
- Mockups si UI/UX

## 📚 Ressources

- [Guide Git](https://git-scm.com/doc)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Markdown Guide](https://www.markdownguide.org/)

## ❓ Questions

Pour toute question :
- Créer une issue avec le label `question`
- Contacter via email : carlos.shop@gmail.com

## 🎉 Reconnaissance

Tous les contributeurs seront listés dans le README !

---

Merci pour votre contribution ! 🙏
