# Site AutomaIA · fiche de référence SEO

## Historique

| Date | Événement | Score |
|---|---|---|
| 2026-12-06 | Premier audit claude-seo (rapport : `agence-ia/seo/automa-ia.net-audit/`) | **55/100** avant corrections (performance non mesurée) |
| 2026-12-06 | `automa-ia.net` devient le domaine principal dans Vercel (`www` → 308), PR #165 (titres, JSON-LD, llms.txt, robots) et PR #166 (FAQ `/hotel-ristoranti`, H1 `/servizi`) en ligne | Constats restants : seulement des points mineurs |
| 2026-12-06 | Search Console validée (propriété de domaine), sitemap envoyé (7 pages) | |
| 2026-12-06 | Recontrôle après corrections (détail : section « Après corrections » du rapport) | **78/100** (performance non mesurée) |
| Décision | **SEO en pause jusqu'au lancement** (P.IVA le 4 janvier 2027). Avis Google seulement avec de vrais clients, après le lancement | |

Prochaines étapes : `agence-ia/seo/automa-ia.net-audit/ACTION-PLAN.md` (recontrôle vers le 6 janvier 2027, avis, rubrique `/guide` avec un article local par mois, page Facebook à renommer « AutomaIA »).

## Search Console : motifs de non-indexation attendus (vérifiés le 7 déc. 2026)

La propriété de domaine couvre aussi les sous-domaines. Ces motifs sont normaux, ne rien corriger et ne pas cliquer sur « Valider la correction » :
- **Page avec redirection** : `www.`, `http://`, `/cliniche`, `/it/…` (307 de next-intl), barre oblique finale. Toutes redirigent vers la bonne page.
- **Autre page avec balise canonique correcte** : variantes d'une même page qui désignent la bonne version.
- **Exclue par la balise « noindex »** : `portal.automa-ia.net/guides/…`, guides génériques de la plateforme Climbo en marque blanche. Voulu (contenu dupliqué chez toutes les agences, et ne doit pas révéler le fournisseur). Non modifiable.
- **Détectée, actuellement non indexée** : site jeune, se résout avec le temps.

À creuser seulement si une page de `automa-ia.net` (it, fr, en) apparaît dans « noindex », « Introuvable (404) » ou « Erreur serveur (5xx) ».

## Hébergement et domaines

- Next.js (App Router, next-intl) dans `agence-ia/site/automaia-web`, déployé par Vercel depuis `main`, projet Vercel « automaia ».
- Domaine principal : `https://automa-ia.net`. `www.automa-ia.net` redirige en 308 vers lui.
- DNS chez **Cloudflare** (`arvind` et `melany.ns.cloudflare.com`), pas chez Wix. L'enregistrement TXT `google-site-verification` de Search Console ne doit jamais être supprimé.
- Langues : `it` sans préfixe (par défaut), `/fr`, `/en`.

## Où vit chaque élément dans le code

| Élément | Fichier |
|---|---|
| `SITE_URL`, email, profils `sameAs` | `lib/brand.js` |
| Canonical, hreflang, og:url, og:title signé « · AutomaIA » | `lib/seo.js` (`buildAlternates`, `buildOpenGraph`) |
| Gabarit de titre `%s \| AutomaIA`, JSON-LD global (`ProfessionalService` + `WebSite`) | `app/[locale]/layout.js` |
| Titres et descriptions par page | `messages/{it,fr,en}.json`, bloc `metadata` |
| FAQ (texte + JSON-LD `FAQPage` généré depuis le même texte) | `messages/*.json` `hotel.faq`, `app/[locale]/hotel-ristoranti/page.js` |
| robots.txt / sitemap.xml | `app/robots.js`, `app/sitemap.js` (liste des routes à tenir à jour) |
| llms.txt | `public/llms.txt` (statique : le mettre à jour quand une page change) |

Piège Next.js : un bloc `openGraph` de page **remplace** celui du layout. Passe toujours par `buildOpenGraph`.

## Faits autorisés dans le JSON-LD et les textes

Vérifiés :
- nom AutomaIA, email `info@automa-ia.net`, basée à Rimini (IT)
- zones de la fiche Google : Rimini, Riccione, Bellaria-Igea Marina, Cattolica
- Instagram `https://www.instagram.com/automa_ia.it/`, Page Facebook `https://www.facebook.com/automa.ia.it` (le site déclare encore l'ancienne URL `profile.php?id=61590386292701`), page LinkedIn `https://www.linkedin.com/company/automa-ia` (pas encore dans `sameAs`). Source : `agence-ia/marque/bios-social.md`
- formules Bronze 149 €, Silver 299 €, Gold 499 € par mois et par structure ; les trois assistants sont inclus dès Silver
- mensuel sans engagement, démarrage immédiat, plateformes Google, TripAdvisor et Booking, sans site web les contenus vont sur les réseaux sociaux (réponses de Hatem, 6 déc. 2026)

À ne pas publier sans accord : téléphone (non noté), adresse précise (masquée sur la fiche Google), nom du fondateur, note ou nombre d'avis. Ajoute l'URL publique de la fiche Google à `sameAs` quand elle est connue.
