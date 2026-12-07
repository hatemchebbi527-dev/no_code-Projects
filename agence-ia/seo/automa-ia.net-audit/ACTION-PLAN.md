# Plan d'action SEO · automa-ia.net

Une tâche à la fois, dans cet ordre. Cocher au fur et à mesure.

## Semaine 1 · Corrections critiques

- [x] **1. Vercel : `automa-ia.net` en domaine principal** · Hébergement · 5 min
  Vercel → projet du site → Settings → Domains → sur `automa-ia.net`, choisir « Primary » (ou éditer `www.automa-ia.net` pour qu'il redirige vers `automa-ia.net` en 308).
  Vérifier : `https://automa-ia.net/` s'affiche sans redirection.
- [x] **2. Mettre en ligne les corrections du code** · Code · 5 min
  Fusionner la branche `claude/serene-wozniak-0a60vr` dans `main`.
  Vérifier : `https://automa-ia.net/llms.txt` répond, le titre de `/audit` ne contient plus « AutomaIA | AutomaIA ».
- [x] **3. Google Search Console** · Hors site · 15 min
  Ajouter la propriété de domaine `automa-ia.net` (TXT ajouté à la main dans Cloudflare, ne jamais le supprimer), soumettre `https://automa-ia.net/sitemap.xml`, demander l'indexation de l'accueil et de `/hotel-ristoranti`.
- [x] **4. Tester les données structurées** · JSON-LD contrôlé en ligne le 6 déc. (ProfessionalService + WebSite). Optionnel : validator.schema.org.

## Semaines 2 à 3 · Impact fort

- [ ] **5. Premiers avis Google réels** · Hors site · **reporté après le lancement de janvier 2027**
  L'activité n'est pas encore lancée : pas de clients, donc pas d'avis à demander avant l'ouverture de la P.IVA. Dès les premiers clients, demander un avis à chacun et répondre sous 24 h.
- [x] **6. FAQ sur `/hotel-ristoranti`** · Code
  5 questions réelles d'hôteliers, réponses courtes et factuelles (prix, délai, données, avis négatifs).
- [x] **7. H1 de `/servizi`** · Code
  « Servizi per hotel e ristoranti a Rimini », avec un H2 avant les cartes.

## Mois 2 · Contenu et autorité

- [ ] **8. Un article local par mois** (ex. « Come rispondere a una recensione negativa: guida per hotel di Rimini »).
- [ ] **9. Aligner le nom « AutomaIA » partout** (page Facebook prévue vers le 24 janvier).
- [ ] **10. Compléter les profils de la marque** dans `lib/brand.js` (`sameAs`) et `components/Footer.js` : ajouter `https://www.linkedin.com/company/automa-ia`, remplacer `profile.php?id=61590386292701` par `https://www.facebook.com/automa.ia.it` (vérifier que c'est la même Page), ajouter l'URL publique de la fiche Google.

## Recontrôle à 30 jours (vers le 6 janvier 2027)

- Search Console : pages indexées = 7 (it) + versions fr/en, aucune « page avec redirection » ni « canonical différent ».
- Relancer cet audit (skill `audit-seo`) et comparer au score de 78/100 après corrections (55/100 avant).
