# Plan d'action SEO · automa-ia.net

Une tâche à la fois, dans cet ordre. Cocher au fur et à mesure.

## Semaine 1 · Corrections critiques

- [ ] **1. Vercel : `automa-ia.net` en domaine principal** · Hébergement · 5 min
  Vercel → projet du site → Settings → Domains → sur `automa-ia.net`, choisir « Primary » (ou éditer `www.automa-ia.net` pour qu'il redirige vers `automa-ia.net` en 308).
  Vérifier : `https://automa-ia.net/` s'affiche sans redirection.
- [ ] **2. Mettre en ligne les corrections du code** · Code · 5 min
  Fusionner la branche `claude/serene-wozniak-0a60vr` dans `main`.
  Vérifier : `https://automa-ia.net/llms.txt` répond, le titre de `/audit` ne contient plus « AutomaIA | AutomaIA ».
- [ ] **3. Google Search Console** · Hors site · 15 min
  Ajouter la propriété de domaine `automa-ia.net` (vérification DNS chez Wix), soumettre `https://automa-ia.net/sitemap.xml`, demander l'indexation de l'accueil et de `/hotel-ristoranti`.
- [ ] **4. Tester les données structurées** · 5 min
  https://search.google.com/test/rich-results sur l'accueil : 0 erreur attendue.

## Semaines 2 à 3 · Impact fort

- [ ] **5. Premiers avis Google réels** · Hors site
  Objectif : 5 avis authentiques sur la fiche AutomaIA (client 7sport, contacts pro). Répondre à chacun.
- [ ] **6. FAQ sur `/hotel-ristoranti`** · Code
  5 questions réelles d'hôteliers, réponses courtes et factuelles (prix, délai, données, avis négatifs).
- [ ] **7. H1 de `/servizi`** · Code
  « Servizi per hotel e ristoranti a Rimini », avec un H2 avant les cartes.

## Mois 2 · Contenu et autorité

- [ ] **8. Un article local par mois** (ex. « Come rispondere a una recensione negativa: guida per hotel di Rimini »).
- [ ] **9. Aligner le nom « AutomaIA » partout** (page Facebook prévue vers le 24 janvier).
- [ ] **10. Ajouter la page LinkedIn AutomaIA et l'URL publique de la fiche Google** dans `lib/brand.js` (`sameAs`) quand elles existent.

## Recontrôle à 30 jours (vers le 6 janvier 2027)

- Search Console : pages indexées = 7 (it) + versions fr/en, aucune « page avec redirection » ni « canonical différent ».
- Relancer cet audit et comparer au score de 55/100.
