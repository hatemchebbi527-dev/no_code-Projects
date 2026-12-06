# Audit SEO · automa-ia.net

> Audit du 6 décembre 2026, méthode du plugin **claude-seo v2.7.1** (AgriciDaniel, licence MIT) : `/seo audit`, `/seo page`, `/seo geo`, `/seo local`.
> Type d'activité détecté : **entreprise locale à zone desservie** (agence marketing, Rimini et Riviera, adresse masquée sur Google).

## Verdict

**Score SEO avant corrections : 55/100** (performance non mesurée, score recalculé sur les 6 autres catégories).

Le site est propre techniquement (HTTPS, HSTS, cache Vercel, robots ouvert, sitemap, 3 langues), mais **un problème bloque tout le reste** : chaque page dit à Google « la vraie adresse est `automa-ia.net` », alors que `automa-ia.net` renvoie vers `www.automa-ia.net`. Google reçoit deux signaux contradictoires sur les 7 pages.

Deuxième frein, hors site : **la fiche Google n'a aucun avis**. Pour une agence qui vend des avis, c'est le premier point que verra un prospect, et le premier facteur du classement local.

## Couverture et limites

| Source | Statut |
|---|---|
| 7 pages du sitemap (it) + `/fr`, `/en` | Analysées (HTML, en-têtes, JSON-LD, `page_checks.py`) |
| Code source `agence-ia/site/automaia-web` | Lu et corrigé |
| PageSpeed / Core Web Vitals | **Non mesuré** (API Google en 429 sans clé) |
| Search Console, GA4, backlinks | **Non disponibles** (aucun accès configuré) |
| Volumes de mots-clés | **Non mesurés** : aucune donnée chiffrée inventée |
| Crawl automatique du plugin | Remplacé par un téléchargement manuel : le conteneur ne résout pas le DNS que le plugin exige |

## Score par catégorie (avant corrections)

| Catégorie | Poids | Score | Résumé |
|---|---|---|---|
| SEO technique | 22 | 60 | Canonical vers une URL qui redirige, sur 7/7 pages |
| Qualité du contenu | 23 | 50 | Pages de conversion courtes (149 à 189 mots), pas de contenu local ni FAQ |
| On-page | 20 | 65 | Marque en double dans 3 titres, 3 titres et 2 descriptions trop longs |
| Données structurées | 10 | 35 | Un seul bloc minimal, sans zone, logo ni profils |
| Préparation IA (GEO) | 10 | 45 | Robots ouvert aux IA, mais pas de `llms.txt`, entité peu décrite |
| Images | 5 | 80 | Textes alt partout, `next/image` |
| Performance | 10 | n/m | TTFB ~0,4 s et cache HIT, sans mesure CWV |

## Constats et corrections

### Critique · Hôte canonique incohérent (7 pages)
- **Preuve** : `https://automa-ia.net/*` répond **308 → `https://www.automa-ia.net/*`**, mais `canonical`, `og:url`, hreflang HTML, sitemap, robots et JSON-LD pointent tous vers `automa-ia.net`. L'en-tête `Link` hreflang de next-intl, lui, pointe vers `www`.
- **Correction** : dans Vercel, déclarer `automa-ia.net` comme domaine principal (www redirige vers lui). Aucun code à changer : tout le site, la fiche Google et les emails utilisent déjà `automa-ia.net`.
- **Vérifier** : `curl -I https://automa-ia.net/` doit répondre 200, et `https://www.automa-ia.net/` doit rediriger vers lui.

### Haute · Fiche Google sans avis (local)
- **Preuve** : `agence-ia/marque/google-business-profile.md`, « aucun avis ».
- **Correction** : demander un avis **réel** aux personnes qui ont vu ton travail (client 7sport, premiers artisans Manuvo, contacts pro). Jamais de faux avis : Google les supprime et peut suspendre la fiche.

### Moyenne · Titres et descriptions · **corrigé dans le code**
- Marque en double (« Audit gratuito · AutomaIA | AutomaIA ») sur `/audit`, `/report`, `/contatti` en it, fr, en.
- `/servizi` passait à 79 caractères, désormais 50.
- Accueil : titre ramené à 57 caractères et différencié de `/hotel-ristoranti` (les deux visaient exactement la même requête).
- Descriptions de l'accueil et de `/audit` (it, fr, en) et de `/hotel-ristoranti` (fr) ramenées sous 150 caractères.
- `og:title` signé « · AutomaIA » automatiquement (`lib/seo.js`).

### Moyenne · Données structurées pauvres · **corrigé dans le code**
- Avant : `ProfessionalService` avec nom, email, `areaServed: "IT"`.
- Après : `@graph` avec `ProfessionalService` (logo, image, Rimini, 4 villes de la fiche Google, domaines d'expertise, profils Instagram et Facebook) + `WebSite`. Aucun téléphone, adresse précise, note ou avis inventés.

### Moyenne · Pas de `llms.txt` (GEO) · **corrigé**
- `public/llms.txt` créé : résumé factuel de l'activité, des 7 pages et des langues, pour ChatGPT, Perplexity et Gemini.

### Moyenne · Image principale de `/chi-sono` chargée en différé · **corrigé**
- `fondatore.jpg` est au-dessus de la ligne de flottaison : passée en `priority` (meilleur LCP).

### Moyenne · Contenu mince et absence de contenu local
- `/audit` 187 mots, `/report` 189, `/contatti` 149 : normal pour des pages de prise de rendez-vous, mais aucune page ne répond aux questions que se posent les hôteliers (« comment répondre à une recensione negativa », « come avere più recensioni Google »).
- **À faire** : une FAQ de 5 questions sur `/hotel-ristoranti`, puis un article local par mois. C'est aussi ce qui fait citer un site par ChatGPT.

### Basse · `/servizi` (`/seo page`)
- H1 générique « I servizi di AutomaIA » et saut de niveau (H1 puis H3 sans H2). Suggestion : H1 « Servizi per hotel e ristoranti a Rimini ».

### Basse · Cohérence de l'entité hors site (`/seo geo`)
- La page Facebook s'appelle « Automaia » au lieu de « AutomaIA » (renommage déjà prévu vers le 24 janvier). Les IA recoupent les noms : les aligner partout.

## Faux positifs écartés
- « Images sans dimensions » sur l'accueil : les images utilisent `next/image` en mode `fill`, dimensionnées par leur conteneur. Pas de décalage de mise en page.
- « hreflang sans auto-référence » : conséquence du problème d'hôte, disparaît avec la correction Vercel.

## Fichiers modifiés dans le site
- `messages/it.json`, `messages/fr.json`, `messages/en.json` : titres et descriptions
- `lib/seo.js` : og:title signé
- `lib/brand.js` : profils officiels (`sameAs`)
- `app/[locale]/layout.js` : JSON-LD enrichi
- `app/robots.js` : sitemap et host dérivés de `SITE_URL`
- `app/[locale]/chi-sono/page.js` : image prioritaire
- `public/llms.txt` : nouveau

Build Next.js vérifié et sortie contrôlée en local (titres, og:title, JSON-LD, robots.txt, llms.txt).

## Après corrections · 6 décembre 2026

Recontrôle sur le site public après la correction Vercel et les PR #165 et #166 (7 pages, mêmes outils, même grille).

**Score : 78/100** (contre 55), performance toujours non mesurée.

| Catégorie | Poids | Avant | Après | Ce qui a changé |
|---|---|---|---|---|
| SEO technique | 22 | 60 | 90 | Hôte canonique cohérent, hreflang correct, Search Console + sitemap |
| Qualité du contenu | 23 | 50 | 60 | FAQ de 7 questions (`/hotel-ristoranti` de 568 à 747 mots) |
| On-page | 20 | 65 | 85 | Plus de marque en double, descriptions courtes, H1 de `/servizi` |
| Données structurées | 10 | 35 | 80 | `ProfessionalService` complet, `WebSite`, `FAQPage` |
| Visibilité IA | 10 | 45 | 75 | `llms.txt`, FAQ citable, entité mieux décrite |
| Images | 5 | 80 | 85 | Photo de `/chi-sono` prioritaire |
| Performance | 10 | n/m | n/m | Non mesurée (pas de clé PageSpeed) |

Ce qui retient encore le score :
- **Contenu (60)** : pas encore d'article local, aucun avis, pages de rendez-vous courtes. Levier principal après le lancement.
- **Profils (`sameAs`)** : la page LinkedIn `linkedin.com/company/automa-ia` manque, et Facebook est déclaré avec l'ancienne URL `profile.php?id=…` au lieu de `facebook.com/automa.ia.it` (sans doute la même Page, à vérifier). Le pied de page du site utilise les mêmes liens.
- Points mineurs : titre de `/hotel-ristoranti` à 66 caractères, titre de `/contatti` jugé court, deux H2 identiques entre l'accueil et `/hotel-ristoranti`.

Ce score mesure l'état du site, pas sa position dans Google : l'effet sur le classement prend plusieurs semaines et se lira dans Search Console au recontrôle de janvier.
