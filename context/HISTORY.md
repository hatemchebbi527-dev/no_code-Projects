# Workspace History

> Journal chronologique de toutes les sessions et décisions importantes.
> Le plus récent en haut. Mis à jour automatiquement par Claude.
>
> **Comment ça marche :** Quand je lance la commande `/update` après une session importante, ou quand je raconte un changement significatif, Claude ajoute une entrée ici automatiquement. Je n'ai pas à écrire ce fichier manuellement.

---

## 2026-12-10

### Dépôt GitHub : on reste public (décision d'Hatem)
- Constat : le dépôt `no_code-Projects` est public. `context/` (CONTEXT.md, HISTORY.md), les scripts de prospection et le kit Climbo sont lisibles par tous, dans `main`, dans 79 autres branches et dans l'historique.
- Options étudiées : A+ (dépôt privé + petit dépôt public pour les images Metricool) et B (sortir les fichiers personnels vers un dépôt privé, nettoyer les branches).
- Risque d'A+ trouvé : avec Vercel en forfait gratuit (Hobby), un dépôt privé peut bloquer les déploiements des sites (automa-ia.net, Manuvo, my-hope-step), car les commits sont signés « Claude ».
- **Décision d'Hatem : le dépôt reste public, sans risque pour les déploiements.** Règle de prudence : ne plus ajouter dans le dépôt d'informations sensibles (nom de l'employeur, données de prospects ou de clients). Elles restent dans la conversation ou dans les outils privés (CRM, Notion).
- Ne pas reposer la question, sauf changement (passage de Vercel en Pro, par exemple).

### Carrousels n°3, n°1 et n°2 programmés
- **Natale** (restaurants, mot-clé NATALE) : vendredi 11 décembre, LinkedIn à 10h (à la main par Hatem), Instagram + Facebook à 15h30 (Metricool).
- **Scheda Google, 10 controlli** (mot-clé CONTROLLO, déclenche un report di visibilità gratuit) : mardi 15 décembre, LinkedIn à 10h (à la main), Instagram + Facebook à 15h30 (Metricool, post n°462834674).
- **Recensione a 1 stella, 3 risposte pronte** (suite du carrousel du 14 décembre, mot-clé RISPOSTA, déclenche l'envoi des 3 réponses en texte puis l'offre du report di visibilità) : jeudi 7 janvier 2027, LinkedIn à 10h (à la main), Instagram + Facebook à 15h30 (Metricool, post n°463020218).
- Générateur commun : `gen_carosello.py natale|scheda|risposte`, charte AutomaIA (bleu nuit, teal, Montserrat, Inter).
- **Carrousel du 21 décembre (« 3 momenti delle feste ») passé en brouillon** dans Metricool, Instagram et Facebook (décision d'Hatem) : 3 slides sur 6 répétaient le Natale du 11, et le reel du 16 dit déjà la même chose. Rien n'est supprimé, on peut le reprogrammer. L'angle hôtel (« alla partenza ») pourra revenir en janvier dans un carrousel dédié aux hôtels.
- **Carrousel du 28 décembre (« 5 domande di fine anno sulla scheda Google ») passé en brouillon** aussi (décision d'Hatem) : 4 questions sur 5 reprenaient le n°1 du 15, la 5e (ChatGPT) le reel du 19. Le feed reste calme entre Noël et le 6 janvier (vœux du 24 et du 31, stories), le n°2 du 7 janvier relance avec un sujet neuf.

### Analyse Instagram et 20 idées de carrousels
- **Point de départ @automa_ia.it** (données Zernio) : 9 abonnés, 51 posts depuis juin, 0 enregistrement sur tous les posts, portée de 0 à 5 depuis le pivot. Seule vraie interaction : le carrousel du 26 juin avec un mot-clé à commenter. Grille encore mélangée avec les anciennes niches.
- **Étude de la niche** : 270 posts publics italiens (10 hashtags hôtellerie et restauration, via Apify, environ 0,70 $). Ce qui marche : le calcul en euros, les avis faux ou négatifs, l'objet du quotidien qui vend, la recherche avec l'IA. Accroches : calcul, contre-pied, scène vécue, auto-test. Carrousels gagnants : listes, check-lists, modèles à copier, avec « commenti PAROLA » pour recevoir le modèle en privé.
- **20 idées de carrousels classées**, avec accroche italienne, mot-clé et justification, dans `agence-ia/contenuti/idee-caroselli-2026-12.md`. Priorité : n°3 (Natale, à publier avant le 15 décembre), puis n°1 (check-list scheda Google) et n°2 (avis à 1 étoile).
- Le compte nosy.aicha apparaît aussi dans Windsor.ai : statut (perso, client ou référence) non précisé.

## 2026-12-08

### Skill video-al-giorno installée (vidéos quotidiennes sur les réseaux)
- Nouvelle skill **`video-al-giorno`** : 7 vidéos verticales par semaine fabriquées avec HyperFrames, puis programmées une par jour avec **Zernio**, après trois validations d'Hatem (idées, vidéos, calendrier) et un « vai » final.
- Installation : Node 22 et FFmpeg déjà présents ; 6 skills HyperFrames installées et copiées dans `.claude/skills/` pour survivre au conteneur cloud ; création de `video/` (fichiers vidéo exclus de GitHub), `registro.md` et `brand.md`.
- **`brand.md` validé** : AutomaIA, offre Reputazione & Visibilità dès 149 €/mois avec 14 jours d'essai, cible hôtels et restaurants de Rimini et de la Riviera, ton clair et rassurant en italien avec le « Lei », invitation finale vers automa-ia.net/report.
- **Connecteur Zernio ajouté dans claude.ai** avec des droits réduits (messages, contacts et calendriers désactivés). Comptes branchés : Instagram **automa_ia.it**, TikTok automaia.it, Facebook automa.ia.it, LinkedIn **profil personnel** (choix d'Hatem). L'Instagram perso hatem.chebbi, branché par erreur, a été débranché.
- Coût Zernio (non vérifié sur la page officielle) : 2 comptes gratuits puis environ 6 $ par compte et par mois, soit environ 12 $/mois pour 4 comptes.
- **À reprendre avant le 7 mars 2027** : passer le connecteur Zernio sur la nouvelle adresse `https://mcp.zernio.com/v2/mcp` (l'API v1 s'arrête à cette date).

### Zernio et Metricool : on garde les deux pour l'instant
- Constat : Metricool était déjà branché (marque « Automa IA » : Instagram automa_ia.it, TikTok, Facebook, fiche Google Business ; pas de LinkedIn). Zernio et Metricool font le même travail de base (programmer, lire les stats), mais Zernio est pensé pour les assistants IA et fournit le lien d'envoi des vidéos dont la skill a besoin.
- **Décision d'Hatem (option 1) : garder les deux, avec une règle.** Les vidéos de la skill `video-al-giorno` passent toujours et seulement par Zernio ; le reste (posts à la main, fiche Google, rapports, concurrents) passe par Metricool ; jamais le même contenu dans les deux. Règle écrite dans `brand.md`.
- Facturation Zernio : formule à l'usage, première facture le 1er janvier 2027, dépense à 0 € au 8 décembre.
- **Rappel dans Google Agenda le lundi 28 décembre 2026 à 18h** : décider de garder les deux outils ou de supprimer Zernio (dans ce cas, débrancher les 4 comptes avant le 1er janvier et adapter la skill pour Metricool).

## 2026-12-07

### Deux nouvelles skills pour le Jarvis
- Trois ressources reçues (newsletter Superproductif) analysées : Claude Academy (cours Anthropic, à suivre soi-même), la doc officielle des skills Claude Code, et le dépôt GitHub VoltAgent « awesome-claude-code-subagents » (100+ subagents). Seul le dernier est installable.
- Constat : la plupart des subagents sont génériques, en anglais et pensés pour les grandes entreprises. **Décision : ne pas les installer tels quels, mais en tirer 2 skills en français adaptées à AutomaIA.**
- **`conception-automatisation`** : cadrage, carte du processus, choix du quick win, spec complète (conditions, erreurs, validation humaine, RGPD, tests), coûts, guide d'audit de 20 minutes en italien et modèle de spec. Inspirée de business-analyst et workflow-orchestrator (licence MIT).
- **`copywriting-site`** : textes de site et landing pages, mode AutomaIA (`messages/*.json`) et mode site client. Inspirée de landing-page-copywriter (licence MIT).

### Essai gratuit de 14 jours réintroduit
- **Décision d'Hatem : essai gratuit de 14 jours sur les 3 formules** (Bronze, Silver, Gold). Revient sur l'offre V1 du 22 novembre, qui l'avait retiré.
- Fichiers alignés : `offers_cta.md`, `CONTEXT.md`, `kit-identite-climbo.md`, skill `automaia-voce` (et son zip, à recharger dans claude.ai).
- Points de vigilance notés avant la décision : 14 jours, c'est court hors saison pour montrer des avis ; les coûts de l'essai sont prélevés sur le solde Climbo ; vérifier que Climbo et Stripe permettent l'essai dans les plans.

## 2026-12-06

### Audit SEO d'automa-ia.net : 55 → 78/100
- Audit avec la méthode du plugin open source **claude-seo** (lancé depuis un clone : les commandes `/plugin` ne sont pas utilisables dans le conteneur cloud). Score de départ **55/100**. Rapport et plan d'action dans `agence-ia/seo/automa-ia.net-audit/`.
- Problème critique trouvé : `automa-ia.net` redirigeait vers `www`, alors que toutes les balises (canonical, sitemap, JSON-LD) annonçaient `automa-ia.net`. **Corrigé dans Vercel** : `automa-ia.net` est le domaine principal, `www` redirige en 308.
- Corrections du code en ligne (PR #165 et #166) : titres sans marque en double, descriptions raccourcies, données structurées enrichies (zones, logo, profils), `llms.txt`, FAQ de 7 questions sur `/hotel-ristoranti` (prix, mensuel sans engagement, démarrage immédiat, sans site web les contenus vont sur les réseaux), H1 de `/servizi`.
- **Google Search Console validée** (propriété de domaine). Le DNS est chez **Cloudflare**, pas Wix : la validation automatique a renvoyé une erreur 401, enregistrement TXT ajouté à la main (ne jamais le supprimer). Sitemap envoyé, 7 pages découvertes.
- **Score après corrections : 78/100**, même grille, performance non mesurée.
- **Décision : SEO en pause jusqu'au lancement de janvier.** Pas d'avis Google avant d'avoir de vrais clients (après la P.IVA du 4 janvier 2027).
- Nouvelle skill **`audit-seo`** (PR #167) : rejoue l'audit sur automa-ia.net ou prépare un « report di visibilità » en italien pour un hôtel ou un restaurant prospect.

## 2026-11-27

### Fiche Google : une fiche validée existait déjà
- Découverte d'une fiche AutomaIA déjà validée, avec nom, catégorie, adresse, zones, téléphone et site corrects, et aucun avis. Décision : la conserver plutôt que la fiche créée la veille, pour garder la validation et l'ancienneté.
- Ordre suivi : compléter d'abord l'ancienne (catégories secondaires, horaires, description, dix services, logo, couverture, captures), vérifier le rendu, puis supprimer les doublons.
- **Doublons supprimés, fiche validée et complète.**
- Contenu de référence regroupé dans `agence-ia/marque/google-business-profile.md`.

## 2026-11-26

### Fiche Google Business Profile d'AutomaIA
- Fiche créée et soumise à validation. Catégorie Agenzia di marketing, zones Rimini, Riccione, Bellaria-Igea Marina, Cattolica, adresse masquée.
- Dix services courts (le champ nom est plafonné à 120 caractères, pas la description), description d'activité de 743 caractères écrite sans lien ni mention de gratuité, les deux étant refusés par Google dans ce champ.
- Couverture 1200 × 675 produite, logo repris de la charte, et captures des tableaux de bord Climbo en marque blanche depuis le compte de démo Manuvo, avec consigne de masquer toute trace du fournisseur.
- Photo du fondateur écartée par prudence vis-à-vis de l'employeur, alors qu'elle figure déjà sur le site et sur LinkedIn.
- Statut : en attente de validation, jusqu'à cinq jours. Ne rien modifier entre-temps.

## 2026-11-26

### Les quatre réseaux sociaux alignés sur la niche hôtels et restaurants
- Point de départ : les bios étaient déjà sur la bonne niche depuis le pivot du 16 nov, mais les **bannières LinkedIn et Facebook annonçaient encore « Recupera fino a 10 ore a settimana · Automazione per studi legali e di commercialisti »**. Visuels régénérés aux bons formats (LinkedIn 1584×396, couverture Facebook passée de 1640×924 à 1640×624 pour épouser l'affichage réel).
- **Fiche de référence créée** : `agence-ia/marque/bios-social.md`, tous les textes prêts à coller avec les limites de caractères vérifiées, les tailles de chaque visuel, l'emplacement de chaque réglage et les limites de chaque plateforme.
- **LinkedIn** : titolo, Informazioni, bannière, 8 catégories dans Servizi, vignette du lien du site, Esperienza réécrite plus deux expériences passées ajoutées, Page entreprise créée (linkedin.com/company/automa-ia). Piège constaté : ajouter une expérience écrase le titre du profil si la case de mise à jour reste cochée.
- **Facebook** : Page confirmée de type Entreprise, nom d'utilisateur `automa.ia.it`, couverture, Détails, 8 spécialités, publication épinglée, bouton *Appeler*. La nouvelle expérience Pages n'a plus de champ Descrizione, la Bio et la publication épinglée en tiennent lieu.
- **Instagram** : nom, bio, lien vers /report, avatar. Handle `@automa_ia.it` conservé. Les 43 publications d'avant le pivot sont gardées, le service d'automatisation restant au catalogue ; elles seront recouvertes par des visuels hôtels.
- **TikTok** : @automaia.it, nom, bio, avatar. Lien cliquable impossible pour l'instant, reporté après l'ouverture de la P.IVA.
- **Avatar unifié** sur fond blanc, `logo-automaia-avatar-white.png`, 1080×1080.

### Correctif du site : les aperçus de liens
- L'image affichée au partage de automa-ia.net montrait encore « Lo studio che recupera fino a 10 ore a settimana · Avvocati · Commercialisti · Cliniche ». Fichier `public/og-image.jpg` remplacé.
- **Bug de fond découvert** : Next.js remplace le bloc `openGraph` du gabarit au lieu de le fusionner. Les pages `/hotel-ristoranti`, `/servizi` et `/chi-sono` définissaient leur propre bloc sans image, et perdaient `og:image`, `og:type`, `og:locale` et `og:site_name` ; LinkedIn affichait alors une image prise au hasard. `/audit` et `/contatti` héritaient du titre générique. Helper `buildOpenGraph` dans `lib/seo.js`, adopté par les six pages, pour que le cas ne se reproduise pas.
- Image de partage dédiée pour `/report`, la page de conversion.
- Caches de partage vidés : Post Inspector LinkedIn et Sharing Debugger Meta.

### Contraintes de plateformes relevées, utiles pour la suite
- Facebook refuse les marques tierces **et ses propres marques** dans le champ Spécialités d'une Page.
- Les publications organiques contenant un lien sont limitées à **deux par mois**, sauf abonnement Meta One. Décision : ne pas s'abonner, le bouton de Page suffit.
- Un changement de nom de Page Facebook bloque le champ **60 jours**. La Page est enregistrée « Automaia » au lieu de « AutomaIA », à corriger vers le 24 janvier 2027.
- TikTok a supprimé la bascule simple en compte professionnel : le lien en bio passe désormais par un compte Business vérifié par documents d'entreprise, donc après la P.IVA du 4 janvier 2027.

## 2026-11-24

### Prospection hôtels et restaurants : workflow n8n et CRM Notion opérationnels (tâche 17)
- Workflow « prospezione hotel-ristoranti Rimini V1 » dupliqué depuis le V4 artisans et adapté nœud par nœud : zones (Rimini en 9 quartiers à cause du plafond de 60 résultats Google, Riccione, Bellaria, Cattolica), catégories hôtels/restaurants (stabilimenti balneari retirés), établissements « fermés temporairement » conservés (saisonniers), exclusions chaînes/portails/associations et employeur, priorité selon la marge sur les avis (note < 4,5 ou < 150 avis), nouveau prompt Claude orienté réputation avec accroche en Lei, rotation par zone et compteur `SALTA` pour avancer d'une exécution à l'autre
- Accès MCP : n8n n'ouvre au MCP que les workflows publiés avec déclencheur Schedule/Webhook/Form/Chat. Publié le temps de la lecture, puis dépublié pour éviter l'exécution automatique du lundi 08:30
- **Nouvelle base Notion « CRM Hotel e Ristoranti — AutomaIA (Rimini) »** créée par Claude (mêmes colonnes que le CRM Artigiani + Chiuso in inverno, Prossimo follow-up, statuts adaptés à la vente AutomaIA), partagée avec l'intégration Notion de n8n
- Test (3 fiches) puis première exécution « Hotel » : **36 hôtels qualifiés** (24 Alto, 12 Medio), 34 avec téléphone, 27 avec email. Aucun marqué fermé pour l'hiver (Google ne signale presque jamais les fermetures saisonnières)
- Défauts d'accroche repérés (voi au lieu de Lei, ton alarmiste, note basse citée, « 4.6 » au lieu de « 4,6 ») : prompt corrigé préparé, à coller à la reprise
- Décision : prospection par téléphone ou sur place avec le report gratuit, pas d'emails en masse (règles du Garante)

### Climbo (23 nov)
- Modèles de demande d'avis email IT + EN créés sur Manuvo (Lei, formulation neutre sans « positiva o negativa »), test d'envoi réel à 0 €
- Automa Risposte : prompt avec vouvoiement obligatoire, mais seul le ton `Formale` a réellement produit le Lei. Objet des réponses aux feedbacks : « Grazie per il Suo feedback »
- Traductions italiennes des textes de la page d'avis (feedback privé, consentement, témoignage vidéo, avis prêt à copier)

## 2026-11-22

### Climbo : plateforme configurée de bout en bout (17 au 22 nov)
- **Identité appliquée** : branding AutomaIA, « Disabilita Branding » activé, assistants renommés **Automa Risposte / Automa Social / Automa Ricerca**, prompts italiens complets avec un bloc de faits client et le CTA « scopri Manuvo », page d'avis en italien, notifications. Tout est consigné dans `agence-ia/climbo/kit-identite-climbo.md`
- **Domaine** : `portal.automa-ia.net` (CNAME Cloudflare → `app.mylocalbusiness.io`) pour l'espace client et les guides. Leçon : ne jamais connecter « Sito Web » sur `portal`, et pas de sous-domaine à deux niveaux (SSL cassé)
- **Manuvo en client de démo complet** sur le plan « Demo AutomaIA » : réseaux connectés, blog Ricerca sur `blog-manuvo.automa-ia.net` (plan B après l'échec du mini-site), 4 articles relus et corrigés, lien Blog dans l'app. Badge d'avis retiré (non cliquable)
- **Coûts** : solde agence ≈ 0,57 $, recharge minimum 100 $. Ricerca et Social mis en pause, seul Risposte reste actif
- **Opt-in** préparé (widget + email italien avec `{{businessName}}` / `{{reportLink}}`) mais **désactivé** sur le site en attendant le support Climbo (case de consentement non obligatoire, texte du bouton « Ricevi » à corriger en « Riceva »)

### Offre V1 adoptée (21 nov)
- **Décision d'Hatem** (PDF `AutomaIA-V1.pdf`, Drive > Climbo) : **Bronze 149 € / Silver 299 € / Gold 499 €** par établissement et par mois, assistants inclus à partir de Silver. Remplace Essenziale 99 / Crescita 149 / Completo 199 et l'essai de 14 jours
- **Alignés sur la V1** : kit Climbo (tableau des quotas et coûts max 9 / 32 / 92 $), site automa-ia.net (it/fr/en), `agence-ia/marque/offers_cta.md`, skill `automaia-voce` (zip reconstruit, version claude.ai vérifiée identique)
- **Trésorerie de janvier 2027** ajoutée au kit : ~266 € (100 $ de recharge + tranche Klarna 166 €), ordre P.IVA → Stripe → plans → recharge à la 1re signature → activation

### Site automa-ia.net réaligné sur la niche
- Landing `/hotel-ristoranti` (photo hero, exemple d'avis + réponse, prix V1), pages `/report` et `/audit` (Calendly), Area clienti et Guide vers `portal`, menu burger, redirection des anciennes pages cliniques, sitemap à jour. Plusieurs PR mergées, la dernière étant la #155

### Suite
- Tâche 17 : workflow n8n « prospezione hotel-ristoranti Rimini V1 » (copie du V4 artisans) avec « Available in MCP »
- Réponse du support Climbo sur l'opt-in, puis modèles italiens de demande d'avis
- Après la P.IVA : Stripe, plans Bronze/Silver/Gold, recharge du solde

## 2026-11-16

### Pivot de niche : hôtels et restaurants en fer de lance
- **Décision d'Hatem** : AutomaIA cible désormais **les hôtels et les restaurants** (Rimini et Riviera romagnole) en priorité, les autres commerces locaux (beauté, fitness, immobilier, commerces de détail) en secondaire. Les anciennes cibles (avocats, comptables, cliniques) sortent du focus. Manuvo (artisans) n'est pas concerné
- **Analyse Claude** : bon choix. Ce sont les secteurs les plus dépendants des avis, donc là où Climbo apporte le plus ; densité exceptionnelle à Rimini ; crédibilité d'Hatem qui travaille dans l'hôtellerie ; Climbo et les automatisations AutomaIA (réponse 24/7 aux demandes de réservation) racontent enfin la même histoire
- **Vigilances notées** : (1) « commerces locaux » trop large, d'où le fer de lance hôtels + restaurants ; (2) saisonnalité : **février à avril = fenêtre de vente idéale** (pré-saison), cohérente avec le lancement après l'ouverture de la P.IVA le 4 janvier 2027 ; (3) employeur : ne jamais utiliser les infos ou contacts de l'hôtel où travaille Hatem, vérifier son contrat (obligation de fidélité, art. 2105 c.c.), pilote dans son hôtel seulement avec l'accord de la direction
- **Fichiers réalignés** dans `agence-ia/marque/` : `audience.md` (ICP hôtels/restaurants, problèmes, calendrier de la Riviera, argument « les avis, ce sont des réservations », conformité), `offers_cta.md` (Reputazione & Visibilità 99/149/199 € en porte d'entrée, Assistente Prenotazioni 24/7 en complément, stand NFC en option, CTA principal « report di visibilità gratuito »), `positionnement.md` (offre phare, bios IT LinkedIn/Instagram/Facebook/TikTok, stratégie : Instagram ~35 %, Facebook ~30 %, LinkedIn ~20 %, TikTok réintégré ~15 %, plus le terrain et les associations locales), `brand_voice.md` et `prompts.md` (ajustements ciblés : cible, FAQ multilingue, synthèse d'avis, qualification de lead, objections)
- **Nouvelle version du skill de voix** `automaia-voce` dans `agence-ia/marque/skill-automaia-voce/SKILL.md` (ICP, offres, piliers, 3 exemples de posts hôtel/restaurant/ChatGPT, interdits : aucun chiffre inventé, aucun faux avis, jamais citer l'employeur, « Assistente » et non « Agente »). Le skill est synchronisé depuis claude.ai : Hatem doit y recharger ce fichier pour que la nouvelle voix s'applique
- **Restent à réaligner plus tard** : textes du site automa-ia.net, lead magnet (guide « 5 automazioni »), grille tarifaire (`agence-ia/offres/`)

### Climbo : compte agence activé à 497 €, MCP connecté, kit d'identité prêt
- **Achat finalisé** : offre **Black Friday à 497 € one-time** (au lieu des 997 € annoncés à l'appel du 12 nov), **0 % de commission à vie**. Paiement via **Klarna**, 1re tranche de **165 €** versée. Le scénario « acompte 150 € + solde 847 € » ne s'applique plus. Les tâches S0 (acompte, signature) sont de fait réalisées
- **MCP Climbo branché** comme connecteur personnalisé claude.ai (URL + en-tête `x-api-key`, méthode officielle Climbo ; la clé n'est jamais passée par le chat). C'est un MCP « explorateur d'API » : deux specs (« Agency Mode » et « Client's Mode »), base `https://api.climbo.com`
- **Ce que l'API permet** : prospection complète (recherche de commerces par catégorie et zone, pipeline, rapports de visibilité, recherche d'emails, cold emails, statuts), gestion des clients (création, plan, statut, email groupé), et côté client (avis, réponses, partage social, feedback privé, fiche Google : description, photos, horaires, services, posts ; sites d'avis, contacts, campagnes, invitations, employés, statistiques, rankings Maps et IA, sentiment)
- **Limite importante** : le **thème/branding agence et les plans sont en lecture seule** via l'API (`GET /theme`, `GET /plans`). L'identité se règle donc à la main dans le dashboard. Connexion des réseaux, domaine et Stripe : dashboard aussi
- **Audit lu via l'API** : nom « AutomaIA » et lien powered-by `www.automa-ia.net` déjà en place ; logo, favicon, logo powered-by = Climbo par défaut ; couleur `#000000` ; police Inter ; arrondi 0 ; assistants sans nom (« AI Agent »). **Un seul plan** : « Demo Plan » gratuit (3 sedi, toutes fonctions). **Un client** : **Manuvo**, actif sur le Demo Plan depuis le 12 nov → il sert de compte de démo réel (Manuvo a une vraie fiche Google)
- **Clarification « marque vs client »** : AutomaIA est la marque au niveau agence (back-office) et peut aussi avoir ses propres comptes clients ; les démos se font avec le compte Sunny Cafe (interface), Manuvo (données réelles) et idéalement un pilote gratuit chez un commerçant de Rimini. Jamais de fausse entreprise ni de faux avis
- **Kit d'identité créé** : `agence-ia/climbo/kit-identite-climbo.md`. Branding : bleu nuit `#0F2A4A`, Inter, arrondi 8, logos de `agence-ia/marque/`. Assistants renommés **« Assistente Recensioni / Social / Visibilità »** (et non « Agente », car la voix AutomaIA interdit le jargon agent/IA face au client), couleurs teal/bleu nuit/ardoise. **3 plans** par établissement : Essenziale 99 €, Crescita 149 € (mis en avant), Completo 199 €, annuel = 10 × mensuel, essai 14 jours, quotas SMS/email/WhatsApp/tokens et règle « dépense max < ~15 % du prix ». Textes italiens du site d'agence avec un seul CTA : « Richieda il Suo report di visibilità gratuito »
- ⚠️ **Rappel fiscal** : tout peut être configuré maintenant, mais **aucun client payant ni lien de paiement public avant l'ouverture de la P.IVA le 4 janvier 2027**
- **Suite** : Hatem applique le kit (15 min), puis Claude vérifie via le MCP ; Stripe, domaine, connexion de la fiche Google et des réseaux de Manuvo ; prompts italiens par secteur ; prospection S2 via le MCP (rapports payants seulement avec son accord)

## 2026-11-12

### Climbo : playground testé en profondeur, italien validé, FEU VERT FRANC
- Hatem a testé le playground (compte démo Sunny Cafe) et envoyé ~20 captures couvrant tout le produit. Verdict de qualité, composant par composant :
  - **Articles GEO** : bons. Localisés (nom + ville + quartier + mots-clés, ex. « caffè specialty a New York »), italien correct
  - **Agent Social** : très bon, surprise. Légendes spécifiques, chaleureuses, naturelles, avec hashtags de marque. Vrai bon copywriting
  - **Dashboards client** (réputation, collecte d'avis, ranking Maps + IA, performance Google + mots-clés, analyse de sentiment) : excellents, en bon italien, vraie preuve de ROI vendable
  - **Classifica AI** : suit le ranking sur ChatGPT/Gemini/Perplexity/Grok → identifié comme le meilleur argument de vente 2026
  - **Classifica Maps + analyse concurrents** : excellent, double usage vente + livraison
  - **Point faible unique** : réponses aux avis du SEO Agent, génériques, sans mots-clés locaux, une petite faute repérée. **Corrigeable par prompt** (le fondateur a confirmé que la qualité dépend du prompt, modifiable). Réserve mineure : 2 articles GEO quasi-dupliqués le même jour
- **Précisions du playground** : il ne permet pas de générer de nouveaux avis (juste explorer) ; l'agent ne répond jamais seul à un avis négatif (laisse le choix au gérant) ; données affichées = démo (Sunny Cafe/New York), donc test grandeur nature à refaire sur une vraie entreprise de Rimini
- **Verdict : feu vert franc.** 5 composants sur 6 bons à excellents, le seul faible étant réglable par prompt. Le risque décisif (italien inutilisable) est définitivement écarté
- **Reste à faire** : payer les 150 € (promo bloquée, déduits), valider 2-3 commerces de Rimini avant le solde de 847 €, lancer en janvier. **Prompts italiens par secteur à construire par Claude APRÈS la signature et l'accès officiel à la plateforme** (décidé par Hatem : pas maintenant)

### Climbo : appel téléphonique passé, les 2 contradictions levées, feu vert conditionnel
- **Appel de vente réalisé.** Toutes les réponses obtenues sur les questions préparées (PDF). Les 2 contradictions décisives sont levées dans le bon sens
- **Commission : 0 % à vie confirmé.** Prix **promo 997 € one-time** (plus de 497/1497 ni de 20 %/3 %). Seuls coûts : Stripe 2-3 % + usage tokens des clients, déjà couvert par leurs abonnements mensuels. Mon ancien calcul de bascule à 5 880 € est donc sans objet
- **Review gating : confirmé qu'il n'y en a pas.** Le client mécontent choisit lui-même d'aller sur Google ou de remplir le formulaire privé vers l'administration. Le chemin public reste ouvert à tous = conforme Google/RGPD. Mon risque n°1 est définitivement écarté
- **Exclusivité confirmée** : 500 cibles, inapprochables par les autres agences dès l'entrée en pipeline. **Peu d'agences Climbo en Italie** (Climbo a démarré aux USA, à peine arrivé en Italie) → Hatem serait un des premiers affiliés italiens, vrai avantage de premier entrant
- **Propriété** : clients 100 % à Hatem, confirmé
- **Acompte de 150 €** : à verser **après** le test du playground ; il est **déduit des 997 €** et **bloque la promo**. Pas de date limite ferme confirmée (donc pas de vraie urgence : une date limite non confirmée n'est pas une date limite)
- **Reste à faire avant tout paiement** : (1) **tester le playground gratuit en italien** (lien reçu) — c'est désormais le SEUL point entre Hatem et le feu vert ; (2) si qualité OK, payer les 150 € (demander s'ils sont remboursables en cas d'abandon) ; (3) valider l'intérêt de 2-3 commerces de Rimini **avant** le solde de 847 € ; (4) lancer en janvier
- **Reco Claude : feu vert conditionnel.** Deal bon et bien négocié (997 € one-time, 0 % commission, conforme, premier entrant Italie, économie : 997 € récupérés avec ~7 mois d'un seul client à 149 €/mois). La décision finale ne dépend plus que de la qualité réelle des agents IA **en italien**. Hatem doit m'envoyer 2-3 sorties du playground (réponse d'avis + article GEO) pour un jugement objectif « vendable ou générique »

### Climbo : analyse des 4 vidéos démo officielles, deux contradictions décisives apparaissent
- Source : 4 vidéos démo italiennes officielles de la chaîne Climbo (publiées 20-26 oct 2026), transcriptions récupérées et analysées : « Demo » (fonctionnement), « Prices » (coûts), « Competition » (exclusivité), « Support »
- **CONTRADICTION 1 — Commission.** La vidéo prix dit clairement : **0 % de commission à vie** si on entre maintenant (« avrai lo 0% per sempre »), seul coût sur les paiements clients = Stripe 2-3 %. Cela **contredit frontalement** le « 497 €+20 % / 1497 €+3 % » qu'Hatem m'avait rapporté. **Conséquence : mon calcul de bascule des plans à ~5 880 € est caduc** (il reposait sur l'écart 20 % vs 3 %). Si 0 % est confirmé, l'économie du deal est nettement meilleure. **À confirmer par écrit sur l'appel**, avec la vraie différence entre les plans 497 € et 1497 €
- **CONTRADICTION 2 — Review gating.** La vidéo « Demo » montre un **filtrage explicite** : clients satisfaits → avis public sur Google/Yelp, clients mécontents → formulaire de feedback privé, résultat annoncé « riceveranno solo recensioni positive sulla piattaforma integrata ». Or le **site** affiche « senza review gating, conforme Google/RGPD ». Les deux ne peuvent être vrais. **C'est le risque n°1** (fiche Google du client sanctionnable). À clarifier : quel comportement est réel, et existe-t-il un mode conforme activable
- **Modèle de coûts clarifié** (vidéo prix) : frais d'entrée unique + coûts variables prélevés sur un « solde agence » rechargeable (SMS ~0,01 $, WhatsApp ~0,03 $, tokens IA 6,60 $/M ; client complet ≈ 1,5 $/mois) + micro-frais 0,35 €/rapport de visibilité et 0,05 €/email trouvé. **Si le solde passe sous zéro, agents IA et messages des clients s'arrêtent** (erreur générique) → responsabilité de garder le solde positif. Marges documentées : Bronze 2 $→99 $ (×50), Argent 6 $→149 $ (×25), Or 17 $→199 $ (×11). Prix **par établissement**. C'est l'agence qui crée ses plans clients (fonctions + limites). Facturation via **le Stripe de l'agence** (versement hebdo), portail white-label, changement de plan en self-service
- **Outils de vente intégrés** (découverte importante, vidéo « Demo ») : pipeline/CRM, recherche d'entreprises sur Google Maps par catégorie/ville, **rapport de visibilité PDF en 1 clic** (position Maps, invisibilité IA, réputation vs concurrents) à imprimer ou cold-emailer, bouton « trouver l'email », formulaire lead-magnet embarquable. Répond à mon plus gros point faible identifié (comment trouver/convaincre des clients)
- **Support/formation** (vidéo « Support ») : tickets <24h + support privé, Academy, formation vente « Sales Accelerator » (live mensuel avec un top vendeur), AMA hebdo, communauté, base de connaissances + assistant IA. Atout réel vu que la vente est mon point faible. Bémol : les revenus mis en avant (« dizaine de milliers $/mois ») sont de l'inspiration marketing, pas une moyenne
- **Exclusivité précisée** (vidéo « Competition ») : réservation de jusqu'à 500 entreprises précises, premier arrivé premier servi, **cibles libérables** (une cible retirée redevient disponible aux autres agences). Confirme : outil de réservation de pipeline, pas un monopole géographique
- **Verdict consolidé** : produit solide, complet, bien outillé pour la vente, économie favorable **si le 0 % de commission est confirmé**. La décision se résume désormais à **lever les 2 contradictions par écrit**, **tester la qualité en italien** sur le playground, et **valider 2-3 commerces** de Rimini. Reco inchangée : plan A, ne rien signer pendant l'appel. PDF italien à régénérer en mettant les 2 contradictions en tête

### Climbo : précisions produit tirées des captures du site, l'analyse s'affine
- **Review gating : il n'y en a pas.** Le site affiche « Conforme, senza review gating » : chaque client reçoit la même invitation, aucun filtre sur les mécontents, conforme aux policy Google et au RGPD. **Mon risque n°1 tombe.** À noter : ça **contredit** l'info initiale d'Hatem (gating « utilisé de façon professionnelle ») ; la version actuelle du site est la bonne et la plus sûre. À reconfirmer verbalement sur l'appel
- **SEO Agent** : confirme explicitement répondre à chaque avis avec « le keyword che posizionano » (mots-clés de ranking). Répond à mon doute sur la première capture où la réponse était générique. À vérifier quand même en italien
- **Exclusivité clarifiée, et ce n'est PAS ce qu'on croyait.** Ce n'est pas un monopole géographique sur Rimini mais la **réservation de jusqu'à 500 entreprises précises** qu'on sélectionne : une fois bloquées, elles sont invisibles aux autres agences Climbo (« chi seleziona per primo ottiene l'esclusiva »). Donc : (a) 500 cibles suffisent largement à verrouiller un pipeline à Rimini, mais (b) ça ne protège que dans l'écosystème Climbo, pas contre un concurrent hors Climbo ni contre une autre agence Climbo travaillant d'autres entreprises. **Conséquence : l'exclusivité est un outil de réservation de pipeline, pas une raison suffisante de payer le plan 1497 €.** Ne pas se laisser vendre le plan cher « pour l'exclusivité »
- **Profondeur produit réelle** (bien plus qu'un outil d'avis) : AI ranking sur ChatGPT/Gemini/Perplexity/Grok, analyse des concurrents de la zone, gestion Google Business Profile, dashboard performance Google (clics, appels, itinéraires), automatisations CRM (avis auto post-vente), QR code par employé avec classement, gestion multi-sites pour les chaînes, website-builder sur domaine client, et possibilité de monter un **team d'affiliés** (vendeurs à la commission, coupons + tracking Stripe automatiques)
- **Rappel du calcul de bascule des plans** : coût A = 497 + 0,20×CA, coût B = 1497 + 0,03×CA ; égalité à 0,17×CA = 1000, soit **CA cumulé ≈ 5 882 €** (≈ 59 mois-clients à 100 €/mois). En dessous le plan A est moins cher, au-dessus le plan B
- **Verdict affiné** : le doute ne porte plus sur la qualité du concept (jugé solide et conforme sur le papier, bien aligné sur les tendances 2026) mais sur trois choses seulement : **exécution en italien** (à tester sur le playground), **équité des termes écrits** (prix, commission, conditions des 500 cibles), et **ma capacité à vendre/livrer**. Reco inchangée : **plan A**, tester avant de payer
- **Ajustements des questions d'appel** : bloc exclusivité reformulé (« les 500 cibles, quel plan ? expiration ? remplaçables ? ») et bloc gating transformé en confirmation (« bien zéro filtrage, conforme Google ? »). **PDF italien régénéré** avec ces changements

## 2026-11-08

### Climbo : évaluation d'une opportunité white-label pour AutomaIA
- **Objet** : Climbo (climbo.com) s'est repositionné en « Review Marketing Flywheel™ », un système de 3 agents IA (SEO répond aux avis avec mots-clés locaux, Social transforme les avis en posts IG/FB/TikTok, GEO écrit des articles de blog localisés + suit le ranking sur ChatGPT/Gemini) revendu **sous ma marque**. L'affiliation pure a disparu (page /affiliate en 404) : c'est désormais un modèle white-label revente pur
- **Modèle économique** : paiement **unique à vie**, clients illimités, **pas d'abonnement**, confirmé par la page de vente italienne. Deux plans : **497 € + 20 %** de commission sur mes abonnements, ou **1497 € + 3 %**. Seuil de bascule calculé : le plan B devient plus rentable au-delà d'environ **5 880 € de CA cumulé** (≈ 5 clients gardés un an). Le choix de plan serait **définitif** (pas d'upgrade A→B ensuite), d'après Hatem
- **Nouveautés nov 2026** : playground gratuit pour tester avant d'acheter, site d'agence clé-en-main, website-builder sur domaine du client, et surtout **exclusivité territoriale** (être la seule agence à vendre leur système dans sa zone). L'offre se vend via un **appel de 10 min** (closing probable)
- **Repère de prix client** tiré d'une étude de cas Climbo : une agence facture ses clients **99 à 479 €/mois**. Valide la fourchette de prix envisagée et montre un plafond plus haut
- **Recommandation Claude** : opportunité jugée cohérente et plus mûre qu'en septembre. **Plan A (497 € + 20 %)** pour limiter le risque tant que le business n'est pas validé. **Ne pas signer pendant l'appel.** Conditions avant tout paiement : (1) tester la **qualité en italien** sur le playground (avis +, avis −, article GEO, changement de ton), (2) valider l'intérêt de **2-3 commerces de Rimini**, (3) obtenir **par écrit** prix exact, commission, et surtout les termes de l'**exclusivité** (zone couverte, contractuelle ou non, dans quel plan, conditions de perte)
- **Points de vigilance** : le « review gating » reste un risque vs les règles Google (le client mécontent doit pouvoir laisser un avis public quand même) ; qualité IA en italien à prouver ; dépendance au fournisseur, **atténuée** car Hatem garde la propriété des clients et des données à 100 % et peut les migrer
- **Positionnement** : produit potentiel **distinct** de la niche cœur d'AutomaIA (professions libérales / artisans / Manuvo). Tête de pont envisagée pour Climbo : **hôtellerie et restauration de Rimini**, secteur où Hatem a crédibilité et accès via son poste de réceptionniste
- **Livrables** : deux PDF d'une page de questions pour l'appel générés, en **français** et en **italien** (dans le scratchpad de session). **Décision non prise, rien acheté à ce jour**

## 2026-11-07

### Manuvo : Google Ads bloqué, et la promesse SMS réapparue dans un texte généré
- **Meta terminé (17a)** : compte publicitaire créé et moyen de paiement enregistré le 7 novembre
- **Google Ads : trois comptes, aucun utilisable.** `312-323-6944` annulé, `231-494-0944` et `787-687-8901` bloqués dans le parcours simplifié de Google, qui ne se termine qu'en lançant une campagne avec un budget. Aucun lien « passer en mode expert » n'est proposé sur les cinq écrans traversés. Sortie prévue : créer un **compte administrateur** puis un compte enfant depuis lui, qui naît en mode expert, ou passer par l'assistance Google gratuite au 800 597 418. Nouvelle étape 17c, cible avant le 7 décembre, à cause de la vérification de l'identité de l'annonceur qui prend des semaines et bloque la diffusion
- **Offre « dépensez 400 € et recevez 400 € » écartée** : ces crédits imposent de dépenser dans une fenêtre courte, environ 60 jours. Avec 105 €/mois de budget Google, il faudrait près de 4 mois. Le risque n'est pas de rater l'offre mais de gonfler le budget pour la rattraper
- ⚠️ **La promesse SMS est réapparue** dans la description d'entreprise que Google a générée automatiquement : « contatti verificati tramite SMS » et « rigorosa politica zero reale contro i numeri falsi ». Google compose ce texte à partir du site **et des pages Facebook, Instagram et TikTok**. Le site ne dit plus cela depuis le 4 novembre, donc la source probable est **les bios des réseaux sociaux**, écrites fin septembre avec l'angle confiance. **À vérifier et corriger** sur les trois comptes `manuvo.it` et sur la fiche d'établissement Google
- Découverte au passage : une **fiche d'établissement Google existe pour Manuvo**. Actif gratuit utile au référencement local à Rimini, à exploiter après le lancement

### Manuvo : compte publicitaire Meta créé (étape 17a)
- Vérification faite depuis `business.facebook.com` : le **portefeuille business « Manuvo » existait déjà**, mais il ne contenait **aucun compte publicitaire**, donc aucune campagne. L'hypothèse prudente écrite dans la roadmap était la bonne
- **Compte publicitaire créé le 7 novembre** dans ce portefeuille. Avancé volontairement du 19 janvier : un compte vide ne coûte rien, mais Meta impose souvent une vérification d'identité, parfois une validation du moyen de paiement de plusieurs jours, et un plafond de dépense sur les comptes neufs. Découvrir ça à trois jours du lancement serait le pire moment
- Rappel pour plus tard : la **devise et le fuseau horaire d'un compte publicitaire ne se changent jamais** après création, contrairement à son nom
- L'étape 17 est donc scindée : **17a** (compte prêt) faite le 7 nov, **17b** (3 campagnes en pause) reste au 19 janvier avec les créas de l'étape 18
- Moyen de paiement : à enregistrer dans Facturation et paiements. Meta fait souvent une autorisation temporaire de quelques centimes et parfois une vérification d'identité, d'où l'intérêt de l'avancer. Rien n'est débité tant qu'aucune campagne ne tourne
- **Nouvelle étape 13c au 13 janvier** : renseigner la P.IVA dans la facturation Meta Ads et Google Ads, avant le premier euro dépensé le 25 janvier. À vérifier avec Fiscozen, parce qu'en forfettario l'achat de publicité à une entité UE suppose en principe une inscription au VIES et une autoliquidation versée par soi-même, donc sans économie automatique de TVA
- Reste ouvert : l'état de Google Ads (compte existant, mode expert, campagnes), non vérifié à ce jour

### Manuvo : la roadmap affirmait deux étapes pub qui n'étaient pas faites
- Point fait sur les **étapes 17 (comptes pub prêts, 3 campagnes en pause) et 18 (6 créas publicitaires)**, portées aux 28 et 30 octobre dans le Bloc B alors que tout le reste du bloc était bouclé
- **Étape 18 : non faite**, et déjà signalée comme telle à deux endroits (`manuvo/MARKETING.md` section 5 et `manuvo/BACKLOG.md`). Ce qui existe : les textes d'annonces (artifact « Annunci Meta e Google »), 5 slides de carrousel 1080×1350 qui sont du contenu organique de Phase 0 et non des créas, et 6 films de marque. Il manque les visuels carrés et verticaux prêts à uploader
- **Étape 17 : impossible à vérifier**, aucune trace dans le repo. Windsor.ai n'a qu'un connecteur Instagram branché, sur le compte **`nosy.aicha`** et non `manuvo.it`, donc aucun compte Meta Ads ni Google Ads lisible. À confirmer par Hatem. À reconnecter si le suivi social Manuvo doit passer par là
- **Correction appliquée** : les deux lignes du Bloc B remplacées par une ligne de renvoi marquée non faite, l'objectif de sortie du bloc ne prétend plus que les campagnes sont construites, et les étapes sont replanifiées dans le Bloc D, l'étape 18 au 12 janvier et l'étape 17 au 19 janvier, donc les créas d'abord puis le montage des campagnes avec elles, avant la Porte 2 du 21 janvier
- Raison du report plutôt que de l'exécution immédiate : aucun euro de pub avant le 25 janvier, et le contenu des créas dépend de deux inconnues, le sort de Twilio au 12 novembre et le compteur d'artisans à la Porte 1 du 18 décembre. Des créas faites début novembre seraient à refaire

## 2026-11-04

### Manuvo : le code de vérification SMS s'affichait à l'écran
- Test de bout en bout du formulaire public, fait en local sur une vraie base Postgres et dans un vrai navigateur, dans la configuration exacte de la production (aucune variable Twilio). Verdict : **un particulier n'était pas bloqué**, le parcours complet marchait, demande créée en base
- **Mais la vérification ne protégeait rien** : sans provider SMS, `startPhoneVerification()` renvoyait le code à 6 chiffres au navigateur et le formulaire l'affichait (« Modalità dev, codice: … »). N'importe qui pouvait donc saisir le numéro d'un tiers, lire le code à l'écran et publier une demande à son nom, avec des artisans payant 4 crédits pour appeler quelqu'un qui n'a rien demandé
- Non exploitable sur le moment : `src/auth.config.ts` redirige `/pubblica`, `/categorie` et `/signup` vers l'accueil tant que `COMING_SOON=1`, vérifié en production. Le trou se serait ouvert le jour du retrait du drapeau, soit le jour du lancement
- **Option retenue (1 sur 3) : bloquer plutôt que laisser passer.** Garde dans `startPhoneVerification()` : en production sans provider SMS, la vérification est refusée avec l'erreur `sms_unavailable`, avant même de créer un code et de consommer le quota du numéro. Message ajouté dans les 5 langues. Conséquence assumée : si Twilio n'est pas live, le formulaire public se bloque au lieu d'accepter des demandes non vérifiées. Un formulaire bloqué se voit tout de suite, un faux lead se découvre après qu'un artisan a payé
- Vérifié sur les trois configurations : production sans Twilio (refus, aucun code, aucune ligne en base), développement sans Twilio (code toujours affiché, tests locaux intacts), production avec clés Twilio (le garde se lève, l'envoi réel est tenté)

### Manuvo : étapes 16 et 16b closes
- **Liste d'attente nettoyée** : Hatem a supprimé lui-même les inscriptions de test créées la veille en vérifiant la page admin « Lista d'attesa ». Il ne reste que les **2 vrais inscrits**. L'étape 16 est terminée
- **Étape 16b faite** : le badge « Contatto verificato » de la bacheca n'apparaît plus que si le provider SMS est réellement configuré. Nouveau helper `isSmsProviderLive()` dans `manuvo/src/lib/sms.ts`, lu à chaque rendu par `manuvo/src/app/dashboard/page.tsx`. Tant que `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN` et `TWILIO_FROM` manquent dans Vercel, `sendSms()` reste en mode dev, aucun numéro n'est vraiment vérifié, donc le badge se tait. Le jour où les clés sont posées, il revient seul, sans redéploiement de code
- Pourquoi c'était urgent : Twilio Verify est reporté aux 5-7 janvier alors que le lancement est le 22 janvier. Le badge serait parti en production en promettant une vérification inexistante, sur le premier argument de confiance de la plateforme
- **Sous-titre coming soon réécrit dans les 5 langues** : « contacts vérifiés par SMS, zéro faux numéro » remplacé par « artisans de la zone, avis réels, contact direct ». Même raison, et la ligne éditoriale était déjà celle-là depuis le 3 novembre pour les légendes de novembre, la page était restée en arrière

## 2026-11-03

### Manuvo : lancement fixé au 22 janvier 2027
- **Décision stratégique** : le lancement passe du 4 décembre au **vendredi 22 janvier 2027**, pour ouvrir la P.IVA le 4 janvier et ne pas perdre une année du régime forfettario à 5 %
- Calendrier marketing Notion recalé : pré-inscriptions artisans (et non inscriptions) jusqu'au 18 décembre avec objectif de 50, fêtes en rythme réduit, flyers privati distribués les 9, 16 et 20 janvier, date publique annoncée le 13 janvier, légendes de novembre réécrites (« a gennaio », sans date ni promesse SMS)
- Plan Twilio : étapes 11a, 11b et 11c reportées du 5 au 7 janvier. Pour réduire le risque, ajout d'un mini-test Verify le 12 novembre, du dossier Sender ID le 7 décembre et d'une version B sans SMS le 14 décembre

### Manuvo : nettoyage avant lancement (étape 16) et liste d'attente
- Outil admin « +3 avis test » / « Reset test » supprimé du code
- Base Neon vidée de toute l'activité de démo (sauvegarde : branche `br-holy-moon`, 30 jours). 7 comptes de test supprimés, dont `admin@manuvo.app` qui avait le mot de passe par défaut écrit dans le code. Seul admin restant : `info@automa-ia.net`, avec ADMIN_EMAIL et ADMIN_PASSWORD ajoutés dans Vercel
- Liste d'attente : 1 inscrit de test supprimé, **2 vrais inscrits** conservés
- Nouvelles fonctions : notification admin (email + push) à chaque nouvelle inscription en liste d'attente, page admin « Lista d'attesa », et accès admin depuis l'app installée sur iPhone en mode coming soon

---

## 2026-10-22

### Prospection artisans Manuvo : workflow n8n + CRM Notion
- Hatem a construit lui-même la prospection artisans : le workflow n8n « prospezione artigiani V4 - Google places to Notion », qui interroge Google Places, fait qualifier chaque fiche par Claude (Punteggio IA, Motivo qualifica, Accroche) et écrit dans le CRM Notion « CRM Artigiani — Manuvo (Rimini) », avec le Place ID comme clé anti-doublon
- L'avancement de chaque artisan vit dans la propriété **Stato** : Nuovo, Da contattare, Contattato, Interessato, Iscritto Manuvo, Non interessato, complétée par Contattato, Ultimo contatto et Follow-up J+4
- **Le Google Sheet « liste des 60 » est abandonné.** Les références au Sheet et à la « colonne pré-accord » ont été remplacées par le CRM dans `manuvo/ROADMAP.md` et dans cinq pages du calendrier Notion (étapes 3, 6a, 6b sem. 1 et sem. 3, 8b)
- Correction de séquencement : l'étape 6a (premiers messages, 16 oct) demandait de noter les réponses dans une base que l'étape 3 ne créait que le 19 oct. L'étape 3 est avancée au 15 oct, avant la première vague
- Offre d'amorçage tranchée (étape 8) : **5 crediti offerts** par artisan inscrit, soit 10 € de valeur. Avec un déblocage à 3-5 crédits, cela couvre **un seul contact**, quatre à cinq fois moins que le repère initial de l'étape (« de quoi débloquer 4 à 5 clients »). Coût pour 40 artisans : 400 € de revenu non encaissé, 0 € de trésorerie. Point de vigilance consigné sur la page Notion de l'étape 8 : si le taux de rachat décroche, c'est ce nombre qu'il faut bouger en premier, pas le prix du crédit
- Parrainage artisan (étape 37) arbitré dans la foulée : **5 crediti au parrain seulement**, au lieu de « 10 a te, 10 a lui ». Le filleul reçoit ses 5 crediti de bienvenue comme tout le monde, sans cumul. 5 crediti devient le point d'entrée unique quelle que soit la source d'inscription, donc la promesse faite aux pré-inscrits de la chauffe tient sans exception. Règle de déclenchement consignée : le crédit tombe à l'inscription du filleul, pas à son premier achat
- Ajouté au CRM pour l'étape 8b : l'option `Pre-iscritto` dans Stato (entre Interessato et Iscritto Manuvo) et la case `Richiamato gennaio` pour le sprint de conversion du 4 au 21 janvier. Les options existantes ont gardé leurs identifiants, aucune fiche n'a perdu sa valeur

### Manuvo : Story sondage Instagram
- Carte de Story 9:16 muette (10 s, 60 fps) portant « Quante volte hai aspettato un artigiano che non è mai arrivato ? », avec la bande y=1150 à 1500 laissée vide pour le sticker sondage. Master sans aucune piste audio, le propriétaire ajoute une musique de la librairie Instagram
- Le viseur HUD a été retiré à la demande de Hatem (« supprime le cadre qui entoure le message »), d'où un rendu v2
- Source dans `manuvo/videos/story-sondaggio-attesa/`, film ajouté à la table Films de `manuvo/videos/BRAND.md`

---

## 2026-10-23

### Manuvo : les previews Vercel migraient la base de production
- Découvert en vérifiant l'application de la migration `add_referral` : elle était entrée en base le **22 octobre à 22:18:04 UTC**, soit **35 secondes après le push** du commit, et seize heures avant le merge de la PR. L'intégration Git de Vercel était connectée en parallèle du workflow GitHub Actions, et `DATABASE_URL` était la même en Preview et en Production : chaque build de preview exécutait donc `prisma migrate deploy` sur la base de production
- Sans dégât ici (migration purement additive), mais une suppression ou un renommage de colonne aurait cassé la production avant toute relecture
- Correctif appliqué dans `manuvo/vercel.json` plutôt que dans l'interface Vercel, parce que `ignoreCommand` prime sur le champ « Ignored Build Step » : `if [ "$VERCEL_ENV" != "production" ]; then exit 0; fi` saute tout build non-production avant que `vercel-build` ne puisse toucher la base. Contrepartie assumée : plus d'URL de preview, on teste en local
- Règle écrite dans `manuvo/docs/DEPLOIEMENT.md` : chaîne de déploiement complète, checklist avant une migration destructive, et la façon de vérifier qu'une migration est passée (le log dit `No pending migrations to apply` quand elle l'était déjà, la base est la seule source de vérité)
- À faire un jour pour récupérer les previews : une base Neon séparée pour l'environnement Preview

### Manuvo : mécanisme de parrainage artisan implémenté
- Constat de départ : les 5 crédits de bienvenue existaient déjà dans le code (`WELCOME_CREDITS = 5` dans `src/lib/constants.ts`, versés à l'inscription et tracés en `BONUS`), mais **aucun mécanisme de parrainage**, ni en base, ni dans le formulaire, ni au backlog. L'étape 37 n'était donc pas exécutable
- Option retenue par Hatem : **crédit versé à l'inscription du filleul, avec plafond**
- Implémenté : auto-relation `referredById` sur `User` + migration `20261023000000_add_referral` ; le code d'invitation est le **matricule du parrain** (ART-0001), déjà unique et déjà affiché, donc rien à générer ; champ « Codice invito » facultatif à l'inscription, prérempli par `/signup?ref=ART-0001` ; `parseMatricule()` accepte ART-0001, art 1, 0001 ou 1
- Garde-fous : code inconnu ou mal formé refusé avec un message clair, auto-parrainage bloqué par email et par P.IVA, plafond de 3 parrainages récompensés sur 30 jours glissants. Au-delà du plafond l'attribution est quand même enregistrée (elle alimente le KPI « ≥ 20 % des inscrits venus du parrainage ») mais les crédits ne sont pas versés : le filleul n'est jamais pénalisé pour le quota de son parrain
- Le crédit du parrain et la création du filleul sont dans la même transaction Prisma, tracés en `BONUS` avec `reference: "referral:<id du filleul>"`, donc exclus du chiffre d'affaires comme les crédits de bienvenue
- Côté interface : carte « Invita un collega » dans l'espace crédits (code, lien prêt à copier, compteur de filleuls, rappel du plafond), et colonne `parraine_par` dans la liste et l'export CSV admin. Traductions ajoutées dans les 5 langues
- Vérifié : `prisma generate` passe, `npm run lint` ne laisse que les 3 problèmes préexistants, `npm run build` sort en exit 0 et `tsc --noEmit` est propre après la génération des types

---

## 2026-10-04

### Manuvo : production vidéo de marque (skill brand-motion-design)
- Skill brand-motion-design installée (repo ouerf-man/brand-motion-design-skill) : vidéos HTML vers MP4 avec 3D, beat, rendu vérifié (couleurs, volume).
- Identité motion Manuvo créée (12 sections, signature « un sixième de tour ») et publiée en artifact.
- Films livrés et mergés : teaser Phase 0 (PR #116 à #118), présentation 3D « argile » 9:16 + 16:9 (PR #122), « Il problema n°1 » 20 s avec beat, copie effets seuls et extrait Story 6 s (PR #123).
- Choix enregistrés dans manuvo/videos/BRAND.md : vidéos en italien, CTA doux « Presto a Rimini · @manuvo.it » tant que Twilio et Stripe Live ne sont pas actifs, logo crème sur fond corail.
- Point de vigilance : les vidéos annoncent la vérification SMS, donc Twilio doit être actif en production au lancement.

## 2026-09-10

### Manuvo : retouches post-production (métiers, notifications push, téléphone)
- **Bacheca filtrée par métiers** : un artisan ne voit désormais que les demandes de ses propres métiers (partout : liste, logo, cloche). Avant, la bacheca montrait toutes les demandes alors que les notifications étaient déjà ciblées. Les filtres de catégorie ne montrent plus que les métiers de l'artisan (PR #41).
- **Admin** : colonne Métiers ajoutée à la liste des artisans + à l'export CSV.
- **Web Push réparé et opérationnel** (PR merges + config Vercel) : après le même piège que Resend (variables non lues au runtime), les **clés VAPID ont été régénérées** proprement et rendues cohérentes (VAPID_PUBLIC_KEY = NEXT_PUBLIC_VAPID_PUBLIC_KEY, VAPID_PRIVATE_KEY correspondante, VAPID_SUBJECT en mailto:). Notification reçue avec son testée sur iPhone en PWA. Service worker renforcé (non silencieux, vibration, renotify, manuvo-v3). Rappel iOS : le web push ne marche que si la PWA est ajoutée à l'écran d'accueil et les notifications autorisées depuis l'app.
- **Validation du téléphone** (PR #42) : le formulaire public refuse un numéro invalide (via libphonenumber-js, selon le pays de la demande) et normalise au format international avant stockage. Évite qu'un artisan paie des crédits pour un contact injoignable.

### Manuvo : marketplace artisans/particuliers construite et déployée (produit AutomaIA)
- Création complète, avec Claude Code, de **Manuvo** (manuvo-automaia.vercel.app) : plateforme qui met en relation des particuliers cherchant un travail à domicile et des artisans, monétisée par des crédits (1 crédit = 2 €, déblocage d'un contact = 3 à 5 crédits, max 3 artisans par demande). Stack : Next.js 16 (App Router, Turbopack), Prisma 6 + PostgreSQL Neon, Auth.js v5, next-intl (5 langues it/en/fr/de/ar + RTL), Tailwind 4. Déploiement Vercel (Root Directory `manuvo`), migrations via connexion directe Neon (contournement du P1002 sur le pooler).
- Socle livré et en ligne : inscription/connexion artisans + admin, packs de crédits, bacheca des demandes avec toutes les règles de déblocage (atomiques), panneau admin (coût par demande, stats), formulaire public sans compte, PWA installable, identité visuelle rouge + landing soignée.
- Fonctionnalités ajoutées et fusionnées dans cette session (PR #27 à #38) :
  - **Matricule artisan** séquentiel (ART-0001) + page admin liste des artisans (nom, email, téléphone, ville, crédits) + export CSV, utile marketing.
  - **Métiers + pays à l'inscription** artisan (prépare le ciblage des notifications).
  - **Mot de passe oublié** : jeton haché, TTL 1h, email via **Resend** (expéditeur de test onboarding@resend.dev pour l'instant).
  - **Pages légales** RGPD multilingues (confidentialité, CGU, cookies, note légale). Titulaire affiché : **AutomaIA**, contact **info@automa-ia.net**, P.IVA laissée vide (à compléter). Cookies strictement nécessaires seulement, donc pas de bannière de consentement.
  - **Notifications** ciblées métier + pays pour les artisans, et **notif de chaque demande pour l'admin** ; centre in-app avec cloche + badge live (endpoint /api/notifications/unread, rafraîchi toutes les 25s + au focus) et **Web Push** (VAPID, service worker). Clés VAPID dans Vercel.
  - **Stripe Checkout** : remplacement du paiement simulé par un vrai paiement. Session Checkout côté serveur + webhook `/api/stripe/webhook` (vérif signature, crédit idempotent via l'id de session). **Testé de bout en bout en mode test** (carte 4242, solde crédité). Idempotence et rejet des signatures invalides validés en local.
- Correctifs notables : contraste (thème clair fixe), euro réel (jamais crédits×2), cartes métiers en colonne pour éviter le débordement multilingue, VAPID subject robuste (normalise mailto:, ne casse plus le build).
- Config Vercel posée par Hatem : DATABASE_URL (Neon), AUTH_SECRET, clés VAPID (public en Config, privé en Sensitive), STRIPE_SECRET_KEY + STRIPE_WEBHOOK_SECRET (mode test, Production).
- **Emails Manuvo mis en production (fin de session)** : domaine **automa-ia.net vérifié dans Resend** (DKIM + SPF ajoutés dans la zone DNS **Wix**, nameservers restés chez Wix), expéditeur passé de onboarding@resend.dev à **no-reply@automa-ia.net** via la variable `EMAIL_FROM`, envoi réel vers n'importe quel destinataire. La réinitialisation de mot de passe fonctionne en production.
  - Débogage clé (plusieurs allers-retours) : les emails ne partaient pas et **aucune ligne n'apparaissait dans Resend**. Cause trouvée via les logs Vercel du POST /forgot ("External APIs: No outgoing requests") : le runtime ne voyait pas `RESEND_API_KEY` (valeur vide ou faute cachée), l'app sautait donc l'envoi en silence. Correctif : **supprimer et recréer la variable** avec une clé Resend neuve (Production coché) + **redéploiement de production sans cache**. Leçons : une variable Vercel ajoutée après un build n'existe qu'après un nouveau déploiement ; le formulaire "mot de passe oublié" ne renvoie jamais d'erreur (sécurité anti-énumération) donc il faut lire les logs ; toujours tester sur l'URL de production (manuvo-automaia.vercel.app), pas une URL de preview.
- **Reste à faire côté Hatem** : renseigner la P.IVA dans les pages légales le moment venu ; **passer Stripe en Live** (vérif compte + IBAN, clés + webhook live) avant d'encaisser de vrais paiements. Pistes futures : domaine manuvo.it, SEO, avis/notation, litiges, profil artisan éditable.

## 2026-08-07

### Élargissement de la niche : dentistes et vétérinaires ajoutés
- Cible étendue au-delà d'avocats/comptables/médecins : ajout des **dentistes et vétérinaires** (cabinets libéraux avec agenda de RDV et données sensibles, cohérents avec l'ICP existant). CONTEXT.md mis à jour en conséquence.

### Workflow n8n "1 idée → 3 plateformes + image" (Jour 17) : débogué et validé de bout en bout
- Workflow d'automatisation de contenu opérationnel : 1 idée → Claude (API) génère 3 textes adaptés (LinkedIn, Instagram, Facebook) + un prompt d'image, puis image générée (OpenAI gpt-image-1) → upload ImgBB → publication auto sur Facebook (Page /photos), Instagram (Graph API, container + publish avec Wait 30s) et LinkedIn (ugcPosts).
- Débogage clé mené en session :
  - **Facebook** : mauvais endpoint (/feed + link) → corrigé en /photos + url + message. Passage en form-urlencoded, token sorti du body (repose sur la credential Query Auth).
  - **Instagram** : erreur "Only photo or video" causée par le PNG → ajout de `output_format: jpeg` sur le node image (l'API IG n'accepte que le JPEG). Wait porté à 30s avant media_publish.
  - **Doublons de nodes** nettoyés (coller un node créait des copies suffixées "1"). Import propre du workflow complet.
  - **Textes vides** : `$('Code ').item` cassait entre branches → remplacé par `.first()` sur Facebook, Instagram et LinkedIn (JSON.stringify supprimait une clé `text` undefined côté LinkedIn = post vide).
  - **Hashtags** ajoutés aux prompts LinkedIn et Facebook (avant : Instagram uniquement).
  - **Erreur "JSON parameter needs to be valid JSON"** sur le node Claude : `=` en double au collage dans un champ déjà en mode Expression.
  - **Prompt image amélioré** : décor adapté au métier de l'idée, variété de cadrage/sujet, fin du cliché "homme assis au bureau" par défaut.
- SÉCURITÉ : token Facebook qui avait été exposé en clair → régénéré (token de Page longue durée), à conserver uniquement dans la credential n8n.

## 2026-06-24

### Jour 16 (Airtable comme CRM) : FAIT ET BRANCHÉ DE BOUT EN BOUT
- Flux complet fonctionnel : formulaire du site AutomaIA → webhook n8n (nouveau workflow "Sito - Nuovo Lead", path /webhook/nuovo-lead) → node Airtable Create → ligne dans la table Prospects. CRM qui se remplit tout seul, validé par soumissions réelles.
- Base CRM créée : `AutomaIA - CRM Prospect` (app2s4sQDVTe8ESGZ), table `Prospects` (tbl2D8SoJfW5RbbX9), 9 champs niche libéraux italiens. 2 fiches d'exemple conservées (Studio Bianchi, Studio Verdi), tests nettoyés.
- Côté site : variable NEXT_PUBLIC_N8N_WEBHOOK_URL configurée dans .env.local (automaia-web) pointant vers le webhook n8n. Site en local pour l'instant (penser à reporter la variable sur l'hébergeur le jour du déploiement).
- Débogage de bout en bout (vrai entraînement) : 1) variable NEXT_PUBLIC lue au démarrage uniquement (redémarrer npm run dev) ; 2) piège Notepad .env.local.txt ; 3) workflow actif = exécutions visibles dans l'onglet Executions, pas sur le canvas ; 4) token Airtable 403 résolu en RÉGÉNÉRANT le token (la credential n8n gardait une ancienne valeur ; modifier les permissions ne suffit pas, il faut resynchroniser la valeur dans n8n). Scopes requis : data.records:write (+ read/schema par sécurité) + accès explicite à la base.
- Doc : agence-ia/automations/jour16-crm-airtable/README.md.

### Jour 15 (première API IA) : FAIT ET EXÉCUTÉ
- Script resume.py exécuté avec succès sur la machine de Hatem : premier appel réel à l'API Claude depuis son propre code Python, résumé du texte italien obtenu en 2 phrases. Jalon du Jour 15 atteint.
- Débogage mené en autonomie guidée sur sa machine Windows : module dotenv manquant (résolu avec `python -m pip install`, piège des deux Python), puis 401 invalid x-api-key causé par le placeholder non remplacé dans .env (longueur lue = 24 = faux texte). Vérification faite qu'aucune variable système n'écrasait le .env, puis recréation propre du .env avec Set-Content. Réflexe de débogage acquis (lire la valeur réellement chargée, isoler la cause).
- Compétence clé acquise : clé API + .env + structure client/messages/réponse/tokens. Brique fondatrice de toutes les futures offres IA.

### Jour 15 (première API IA) : script écrit et câblé, reste l'exécution avec clé perso
- Script resume.py écrit et commenté dans agence-ia/automations/jour15-api-claude/ : appel API Claude (modèle Haiku) pour résumer un texte italien, avec affichage des tokens (input/output) pour visualiser la facturation.
- Pédagogie : les 5 briques commentées dans le code (clé API, fichier .env, client, messages, tokens). README mis à jour avec les étapes de lancement et un rappel des 5 briques + pistes pour aller plus loin.
- Robustesse : si la clé manque, le script s'arrête proprement avec un message d'aide (testé en session, code de sortie 1, pas de crash).
- SDK anthropic 0.111.0 + python-dotenv validés (import OK). .env.example (modèle sans secret) ajouté ; exception ajoutée dans agence-ia/.gitignore pour versionner les .env.example tout en continuant de bloquer les vrais .env.
- BLOCAGE RESTANT (inchangé) : pas de clé API Anthropic dans l'environnement web et je ne peux pas en créer une. Geste final côté Hatem sur sa machine : créer la clé sur console.anthropic.com, `cp .env.example .env`, y coller la clé, `pip install -r requirements.txt`, `python3 resume.py`. ~2 min.
- ALERTE SÉCURITÉ repérée : le fichier .env à la RACINE du repo (token JWT n8n) était TRACKÉ par git (pas couvert par agence-ia/.gitignore qui ne protège que le sous-dossier).
- CORRECTION FAITE : .env racine retiré du suivi git (git rm --cached, fichier local conservé) + création d'un .gitignore racine qui bloque .env / *.env / clés / secrets et garde l'exception .env.example.
- ACTION RESTANTE CÔTÉ HATEM (importante) : le token reste présent dans l'HISTORIQUE git des commits précédents (toujours sur GitHub). Le retrait du suivi ne purge pas l'historique. Remède : RÉGÉNÉRER le token dans n8n (révoquer l'ancien, créer un nouveau). Une fois l'ancien révoqué, sa présence dans l'historique est sans danger. Option 1 retenue (régénérer, sans réécrire l'historique) plutôt que filter-repo/BFG.
- RÉSOLU le 24/06 : clé n8n identifiée (clé API publique de l'instance n8n.freelancerai.eu, utilisée uniquement par l'outil n8nac pour synchroniser les workflows-as-code de workflows/n8n-as-code/). Aucun code applicatif ne l'utilisait (le site utilise une URL de webhook, pas la clé). Ancienne clé "Jarvis-N8N" déjà expirée et supprimée. Nouvelle clé créée dans n8n, validée par appel direct à l'API n8n, puis branchée à n8nac via `--api-key-stdin` (en local, hors git). `npx n8nac list` fonctionne à nouveau. Volet sécurité clos.
- Débogage notable : 401 répétés causés par le presse-papier (copier la commande écrasait la clé à coller) ; résolu en passant la clé par une variable PowerShell ($k) puis en la pipant vers n8nac. Réflexe d'hygiène rappelé : ne jamais afficher/screenshoter une clé.

### Jour 26 (closing + objections) : doc FAIT, entraînement à faire
- Doc "5 objections → réponses" créé dans agence-ia/offres/obiezioni-risposte.md, en italien (Lei), aligné brand_voice.md et grille-tarifaire.md.
- Couvre les 5 objections clés : prix, temps, "l'IA me dépasse", "pas pour mon secteur", confiance/données. Chaque réponse en méthode 3 temps (accueillir, recadrer, rendre la main), + variante "pas maintenant" + rappels closing (réponse courte puis silence, ne jamais baisser le prix mais réduire le périmètre, honnêteté > enthousiasme).
- Reste l'entraînement (jeu de rôle prospect) pour cocher le Jour 26 à 100%.

### Jour 25 (proposition 1 page) : FAIT
- Modèle de proposition commerciale d'une page créé dans agence-ia/offres/modello-proposta.md, en italien (vouvoiement "Lei"), aligné sur brand_voice.md et grille-tarifaire.md.
- 6 sections à champs `{{ }}` à dupliquer par prospect : situation actuelle (mots du client), ce que je propose (en résultat), livrables concrets, délais, investissement (tableau forfait + mensuel), prochain pas (une seule action datée).
- Inclut l'explication de la logique de chaque section + règles transverses (une page max, une seule offre recommandée à l'écrit, date de validité, toujours partir de l'audit du Jour 23) et le mode d'emploi par prospect.
- Ne demandait pas la machine locale (rédaction). Fait en session.

### Point d'avancement plan 30 jours + J18 (Make.com) écarté
- Revue de l'état réel des Semaines 1 à 3, croisée avec le compagnon 30 jours :
  - **Semaine 1 (J1 à J7) : 100% faite.**
  - **Semaine 2 (J8 à J14) : sautée volontairement** (site WordPress redondant avec le site Next.js existant).
  - **Semaine 3 (J15 à J21) :** J19 couvert dans les faits par l'assistant emails (try/catch + branche erreur + notif Telegram du 23/06), J20 et J21 faits.
- **Décision stratégique : Jour 18 (comparaison Make.com) ÉCARTÉ.** n8n est déjà l'outil par défaut et maîtrisé ; comparer Make maintenant ne rapproche pas d'un client. Gardé en réserve si un prospect impose Make.
- **Jours restant en attente sur la Semaine 3 : J15, J16, J17** (volontairement gardés dans la liste à reprendre).
  - J15 : 1ère API IA en script Python (scaffold créé, exécution à faire sur la machine locale : clé API + Python).
  - J16 : Airtable comme CRM (pas commencé).
  - J17 : automatisation de contenu, 1 idée → 4 déclinaisons plateformes (pas fait ; distinct de l'assistant emails).
- Note : l'assistant emails (22-23/06), hors numérotation du plan, a fait pratiquer en réel les compétences de J15 (API IA), J17 (prompt + automatisation vendable) et J19 (fiabilité). L'avancement de fond dépasse le compteur du plan.

### Plan 30 jours : WordPress sauté, passage Semaine 3, Jour 20 (offre packagée)
- Décision stratégique : Semaine 2 (site WordPress + Elementor) SAUTÉE, car le site AutomaIA existe déjà en Next.js. Refaire un site WordPress serait redondant. WordPress reste une compétence vendable à apprendre plus tard sur un site démo si besoin. Passage direct à la Semaine 3
- Jour 15 (première API IA en script Python) : dossier scaffold créé (agence-ia/automations/jour15-api-claude/ avec README + requirements.txt), mais EXÉCUTION REPORTÉE car Hatem n'était pas sur sa machine (clé API + Python requis en local). À reprendre sur sa machine : créer clé API console.anthropic.com, .env, puis écrire et lancer le script
- **Jour 20 (packager une offre) : FAIT.** Fiche offre "Assistant Email Intelligent" créée dans agence-ia/offres/assistant-email.md. Positionnée en porte d'entrée / quick win, basée sur l'actif réel (assistant emails). Contient périmètre, limites assumées, délai (5 à 7 jours), processus client, et script de démo Loom de 60s. Prix provisoires retenus (niveau moyen) : forfait de mise en place 600 € + abonnement 79 €/mois, à confirmer au Jour 24
- **Jour 21 (lead magnet) : FAIT.** Guide "Cinque automazioni per guadagnare fino a 10 ore a settimana" rédigé en italien dans agence-ia/lead-magnet/guida-5-automazioni.md, puis mis en forme dans Canva (design on-brand, lien édition https://www.canva.com/d/XzCioKXQlcC-P1y). Reste à Hatem : ajouter le lien d'audit sur le CTA et exporter en PDF
- Cohérence des messages corrigée : le lead magnet annonçait 5h, réaligné sur la promesse de marque "fino a 10 ore a settimana" (celle du site et de l'offre), avec ré-estimation honnête des temps par automatisation. Important pour ne pas perdre la confiance des prospects (incohérence repérée par Hatem)
- **Jour 24 (pricing) : FAIT.** Grille tarifaire 3 paliers avec logique d'ancrage (agence-ia/offres/grille-tarifaire.md) + calculateur ROI HTML on-brand en italien (agence-ia/offres/calcolatore-roi.html). Prix validés par Hatem : Assistente Email 600 € + 79 €/mois ; Studio Automatizzato 1 490 € + 149 €/mois (cible, "più richiesto") ; Studio 360 2 490 € + 249 €/mois (premium) ; option Presenza Online 900 € + 49 €/mois. Modèle forfait + abonnement, récurrent prioritaire
- Script de démo Loom de l'offre traduit en italien (versione "Lei") dans la fiche offre
- Portfolio : fiche Assistant emails finalisée avec lien vidéo démo Google Drive (penser à vérifier le partage public en navigation privée)

---

## 2026-06-23

### Assistant emails validé de bout en bout + 3 améliorations à ajouter
- Le workflow assistant emails est désormais testé et fonctionnel intégralement : Gmail Trigger → API Claude → parsing → node IF (filtrage est_client) → brouillon Gmail. Un vrai mail client part dans la branche true et génère un brouillon, les newsletters/notifications sont filtrées dans la branche false
- Débogage clé résolu : le body du node HTTP Request renvoyait `[object Object]` (JSON invalide). Solution = envelopper l'objet dans `JSON.stringify(...)` dans l'expression n8n, pour produire une vraie chaîne JSON et laisser n8n échapper proprement les sauts de ligne et guillemets du mail
- **Piste 1 (Threading) : FAITE et validée.** Thread ID branché sur `$('Gmail Trigger').item.json.threadId`, sujet gardé EXACT (sans "Re:", indispensable pour le rattachement au fil), et destinataire corrigé en `$('Gmail Trigger').item.json.from.value[0].address` (le champ `from` est un objet, pas une chaîne ; `headers.from` renvoyait "From: ..." invalide). Testé depuis une adresse externe (Yahoo) : le brouillon apparaît dans la bonne conversation, adressé au bon destinataire, réponse personnalisée au prénom de l'expéditeur
- **Piste 2 (Robustesse) : FAITE.** Node Code blindé avec try/catch, isolation du bloc JSON (entre 1ère { et dernière }), optional chaining et valeurs par défaut. Si JSON illisible : pas de crash, pas de brouillon foireux, champ `erreur_parsing: true`
- **Piste 3 (Extension) : FAITE.** Notification Telegram en temps réel. Choix du canal après analyse : Telegram retenu plutôt que WhatsApp (WhatsApp impose un modèle de message pré-approuvé par Meta pour les notifs proactives, trop de friction). Bot créé via BotFather, chat ID récupéré via @userinfobot, node Telegram branché en parallèle sur la sortie `true` du node IF. Message reçu et validé : expéditeur + urgence + résumé à chaque vrai mail client
- **Bilan : assistant emails 100% terminé** (filtrage + threading + robustesse + notif Telegram). Actif complet et démontrable en prospection

---

## 2026-06-22

### Premier actif démontrable : assistant de réponse aux emails (n8n + API Claude)
- Construction d'un workflow n8n complet et fonctionnel : un email arrive (Gmail Trigger) → l'API Claude (modèle Haiku) lit et comprend le mail → un node Code parse la réponse JSON → un brouillon de réponse est créé dans Gmail, prêt à relire et envoyer
- Choix produit : génération d'un BROUILLON (pas d'envoi automatique), pour que l'humain valide avant envoi. Argument de vente clé : zéro risque, le client garde le contrôle
- Débogage réalisé en autonomie guidée : champ du corps du mail (snippet vs text, Simplify désactivé sur le Gmail Trigger), nettoyage des balises markdown ```json renvoyées par Claude avant JSON.parse, et correction du rôle dans le prompt (Claude écrit AU NOM de Hatem vers l'expéditeur, pas l'inverse)
- Ajout d'un filtrage (node IF sur un champ est_client classifié par Claude) pour ne générer un brouillon que sur les vrais messages clients, en ignorant newsletters et notifications
- Statut : noté comme premier actif concret démontrable en prospection, pitch "j'installe un assistant qui pré-rédige vos réponses clients, vous validez en un clic"

---

## 2026-06-19

### Marque AutomaIA finalisée + Semaine 1 du plan complète (Jours 1 à 7)
- Marque créée : nom AutomaIA (domaine automaia.net), logo (horloge + boucle d'automatisation, couleurs bleu nuit + teal), et kit visuel complet (logo multi-versions, bannières LinkedIn et Facebook, avatar rond, favicon, icône fond blanc)
- Jour 1 du plan : positionnement.md (offre phare "récupérer jusqu'à 10h/semaine", synthèse ICP, 4 bios italiennes, stratégie de comptes par plateforme)
- Jour 2 : workflow n8n de veille RSS Google News vers Google Sheet
- Jour 3 : prompts.md, bibliothèque de 10 prompts business (3 testés et validés)
- Jour 4 : webhook + HTTP Request (comprendre comment 2 apps se parlent, test webhook via curl)
- Jour 5 : filtre par mots-clés (node Code JavaScript), workflow de veille finalisé (seules les actus pertinentes arrivent dans le Sheet)
- Jour 6 : documentation du workflow (automations/veille.md) + premier post "build in public" rédigé et PUBLIÉ sur LinkedIn (jalon : première publication AutomaIA)
- Jour 7 : bilan Semaine 1, quiz n8n réussi (8/10), 3 posts d'avance créés (contenuti/posts-settimana2.md)
- Workflow de publication Instagram automatisée fonctionnel (API Meta, flux de publication en 2 étapes)
- Décision stratégique : TikTok retiré de la stratégie marketing, la cible (avocats/comptables) n'y est pas en posture professionnelle. Priorité LinkedIn, puis Facebook et Instagram
- Prochain enjeu identifié : construire le réseau LinkedIn (0 relation) pour donner de la portée aux publications

---

## 2026-06-16

### Première proposition client + lancement du plan 30 jours
- Réalisation d'un site web (7sport-agency.vercel.app) pour un client réel avec Claude Code, fini et envoyé pour validation. Première proposition concrète envoyée à un prospect
- Adoption du plan d'apprentissage "Compagnon 30 jours Claude Code" (sauvegardé dans context/import/) : programme jour par jour couvrant n8n, WordPress/Elementor, API IA, automatisation et prospection

### Définition de la niche + fondation de marque de l'agence
- Création du dossier projet `agence-ia/` (marque/, automations/, site/, journal.md, .gitignore protégeant les secrets)
- Choix de la niche fer de lance après recherche : cabinets de professionnels libéraux (avocats, comptables, médecins), médecins en dernier à cause des contraintes sur les données de santé
- Rédaction des 4 fichiers de marque fondateurs :
  - `audience.md` : ICP, 4 problèmes clients, promesse de récupérer jusqu'à 10h/semaine, argument confidentialité
  - `brand_voice.md` : voix claire/rassurante/concrète/honnête, vouvoiement chaleureux, zéro jargon technique
  - `offers_cta.md` : 3 offres avec "Cabinet automatisé" en porte d'entrée, modèle forfait de mise en place + abonnement mensuel récurrent
  - `graphics_brief.md` : charte validée, palette bleu nuit (#0F2A4A) + accent teal (#16B8A6), titres Montserrat / corps Inter

---

## 2026-05-23

### Installation initiale du Jarvis
- Workspace personnalisé pour Hatem, basé à Rimini (Italie)
- Profil principal : Employé en reconversion vers Indépendant / Entrepreneur IA
- Activité : Réceptionniste de nuit en hôtel, en formation active pour devenir freelance IA
- Objectifs court terme identifiés : décrocher un premier client freelance en IA, lancer un projet d'automatisation pour une entreprise locale
- Vision long terme : lancer une agence IA, quitter l'emploi actuel, atteindre la liberté financière et sociale
- Projets actifs au démarrage : formation Claude Code, automatisations n8n, développement web/apps pour premiers clients
- Domaine d'aide prioritaire : productivité et organisation au quotidien
- Style de communication choisi : mélange selon le contexte (direct pour le simple, pédagogique pour le complexe)
