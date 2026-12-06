# Actions hors site · pièges déjà rencontrés

À donner à l'utilisateur une par une, en attendant sa confirmation, puis à vérifier depuis le conteneur.

## Vercel · choisir le domaine principal

Objectif : l'hôte servi doit être celui des balises (pour AutomaIA, `automa-ia.net` sans www).

Vercel refuse de rediriger `www` vers un domaine qui est lui-même une redirection : la liste reste sur « No Redirect ». L'ordre compte :
1. Settings → Domains → sur l'apex, **Edit** → **Connect to an environment** → Production → Save.
2. Sur `www`, **Edit** → **Redirect to Another Domain** → 308 → l'apex → Save.

Entre les deux étapes, les deux hôtes servent le site : rien ne casse.

Vérifier : `curl -sS -o /dev/null -w "%{http_code} %{redirect_url}" https://www.<domaine>/` doit donner `308 https://<domaine>/`.

## Google Search Console avec un DNS Cloudflare

- Propriété de type **Domaine**. Google détecte le fournisseur DNS tout seul.
- Le bouton « Lancer la validation » (Domain Connect Cloudflare) a renvoyé **Unauthorized 401**. Contournement fiable : choisir « Tous les autres fournisseurs », copier le TXT, puis dans dash.cloudflare.com → domaine → DNS → Records → Add record : TXT, Name `@`, Content le code, TTL Auto. Prévenir l'utilisateur de ne toucher à aucun autre enregistrement (Vercel, emails Resend).
- Si l'utilisateur n'a pas accès au DNS : propriété **préfixe d'URL** avec une balise meta (`metadata.verification.google` dans `app/[locale]/layout.js`), puis PR.
- Pour savoir où est le DNS sans résolution locale : `firecrawl_scrape` sur `https://dns.google/resolve?name=<domaine>&type=NS` (1 crédit). curl vers dns.google est bloqué par le proxy.

## Sitemap dans Search Console

Sur une propriété de domaine, saisir l'URL complète `https://<domaine>/sitemap.xml`. `sitemap.xml` seul déclenche « Adresse de sitemap incorrecte ». Si la ligne affiche déjà « Opération effectuée », c'est réussi : rien à refaire.

Ensuite, utiliser « Inspecter l'URL » puis « Demander l'indexation » pour l'accueil et la landing principale seulement. Le sitemap couvre le reste. « Cette URL est sur Google » est un bon signe : la demande sert à faire relire la nouvelle version.

## Avis Google

- Seulement de vrais clients ou de vraies personnes qui ont vu le travail. Pas d'avis du gérant, de sa famille ou de ses collègues, rien en échange d'un avis.
- AutomaIA : rien avant le lancement (P.IVA le 4 janvier 2027). Ensuite, demander un avis à chaque client et répondre sous 24 h.

## Mesures impossibles sans compte

- PageSpeed Insights : l'API répond 429 sans clé. Proposer `request_credential` pour `www.googleapis.com` si l'utilisateur veut les Core Web Vitals, sinon écrire « non mesuré ».
- Search Console, GA4, backlinks : non connectés au conteneur. Demander une capture à l'utilisateur si besoin.
