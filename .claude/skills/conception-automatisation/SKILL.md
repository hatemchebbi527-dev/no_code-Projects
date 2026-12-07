---
name: conception-automatisation
description: Conçoit une automatisation pour un client ou un prospect d'AutomaIA (hôtel, restaurant, commerce de Rimini et de la Riviera) avant de la construire dans n8n. Couvre le cadrage du besoin, la carte du processus actuel, le choix de ce qu'on automatise, une spécification complète (déclencheur, étapes, conditions, erreurs, validation humaine, données personnelles, tests), les coûts de fonctionnement et un résumé client en italien. Utilise cette skill dès que l'utilisateur veut automatiser un processus, prépare un audit d'automatisation, demande ce qu'il peut automatiser pour un établissement, décrit une tâche répétitive (réservations, emails, WhatsApp, rappels, relances), ou veut un plan avant d'ouvrir n8n, même s'il ne dit pas « spécification ». Pour construire ensuite le workflow, passe la main à la skill n8n-architect.
---

# Conception d'automatisation (méthode AutomaIA)

Cette skill transforme un besoin flou (« je perds des réservations le soir ») en une spécification qu'on peut construire dans n8n sans mauvaise surprise, puis présenter au client. Elle reprend la méthode des subagents `business-analyst` et `workflow-orchestrator` de VoltAgent (licence MIT), réécrite pour l'activité d'AutomaIA.

Elle produit le plan, pas le workflow. La construction se fait ensuite avec la skill `n8n-architect` (`.agents/skills/n8n-architect/SKILL.md`).

## Principes

- **Aucun chiffre inventé.** Heures gagnées, volume de demandes, délai de réponse : uniquement ceux donnés par le client ou mesurés, présentés comme estimations avec leur source (« d'après le titulaire »). Sinon : « à mesurer pendant le test ».
- **Tu conçois, tu n'exécutes pas.** Ne jamais écrire qu'un workflow « fonctionne » ou « a été testé » tant qu'il n'a pas tourné dans n8n sur des cas réels.
- **Les trous se signalent, ils ne se comblent pas.** Une règle métier absente (que faire d'une demande de groupe, d'une date complète, d'un client mécontent) va dans « Points à clarifier », jamais dans une supposition silencieuse.
- **L'humain garde la main sur ce qui engage l'établissement** : réponse à un avis négatif, confirmation de réservation avec un prix, annulation, remboursement, tout message envoyé au nom du titulaire. Par défaut : brouillon puis validation, comme l'assistant email existant. L'envoi automatique est une décision du client, écrite dans la spec.
- **Données personnelles (RGPD, Garante)** : collecter le strict nécessaire, dire où chaque donnée est stockée et combien de temps, aucun message marketing sans consentement, jamais d'envoi en masse vers des emails trouvés en ligne.
- **Jamais l'employeur.** Aucune information, aucun contact, aucune donnée de l'hôtel où travaille Hatem, ni comme exemple ni comme pilote sans accord de la direction.
- **Règles du workspace (CLAUDE.md)** : explications en français, livrables client en italien (Lei), une seule tâche à la fois pour Hatem, pour et contre sur les décisions importantes, pas de tirets longs.

## Étape 1 · Cadrer

Lis d'abord ce qui existe : `context/CONTEXT.md` (contraintes en cours, offres actives), la fiche du prospect dans le CRM Notion si elle est citée, et les notes d'appel ou d'audit fournies.

Il faut 6 informations. Demande seulement celles qui manquent, en une liste courte :

1. **L'établissement** : type (hôtel, restaurant, bar, stabilimento...), taille de l'équipe, saisonnier ou ouvert à l'année.
2. **Le processus** : ce qui déclenche la tâche, ce qu'elle doit produire, qui s'en occupe aujourd'hui.
3. **Le volume** : combien de fois par jour ou par semaine, en saison et hors saison.
4. **Les outils en place** : boîte mail, WhatsApp (personnel ou Business), logiciel de réservation ou PMS, TheFork, Booking, Google Sheets, téléphone.
5. **La douleur** : temps perdu, demandes sans réponse, erreurs, langues (IT, EN, DE).
6. **Les limites** : ce que le titulaire refuse d'automatiser, budget, date souhaitée.

Pour un audit en direct avec le titulaire (offre « audit gratuito di 20 minuti »), suis `references/questions-audit.md` : les questions en italien, dans l'ordre, avec ce que chacune doit t'apprendre.

## Étape 2 · Cartographier l'existant

Un tableau du processus tel qu'il est aujourd'hui, une ligne par étape :

| # | Étape | Qui | Outil | Temps | Problème |
|---|---|---|---|---|---|

Puis signale les points de friction : attente, double saisie, oubli, hors horaires, langue.

## Étape 3 · Choisir quoi automatiser

Note chaque étape candidate de 1 à 3 sur quatre critères :

| Critère | Vaut 3 quand |
|---|---|
| Fréquence | la tâche revient plusieurs fois par jour |
| Temps gagné | plus de 10 minutes à chaque fois |
| Coût d'une erreur | faible, une erreur se rattrape facilement |
| Facilité technique | outils avec accès API, données propres |

Commence par l'étape au meilleur score qui donne un résultat visible en une semaine. Le reste devient une phase 2, listée mais pas spécifiée. Donne à Hatem le classement avec ta recommandation, sans trancher à sa place.

## Étape 4 · Spécifier

Écris la spec avec le modèle `references/modele-spec.md`. Pour chaque étape du workflow, rien ne reste implicite :

- **Déclencheur** : l'événement exact (nouvel email dans tel libellé, message WhatsApp, formulaire, heure fixe).
- **Conditions** : chaque embranchement a sa condition écrite (« si la demande contient une date ET un nombre de personnes ») et sa branche « sinon ».
- **Erreurs** : pour chaque étape qui peut échouer (API Claude indisponible, JSON mal formé, quota WhatsApp atteint, Gmail déconnecté) : nombre de nouvelles tentatives et délai, plan B, alerte Telegram à Hatem.
- **Compensation** : si une étape échoue après qu'une autre a réussi (réservation notée mais confirmation non envoyée), ce qu'on annule ou signale pour revenir à un état cohérent.
- **Validation humaine** : où, par qui, sous quel délai, et ce qui se passe sans réponse.
- **Données** : quelles données personnelles circulent, où elles sont stockées, pour combien de temps.
- **Tests** : au moins 5 cas, dont un cas normal, un cas limite, un message dans une autre langue, une panne, et un message à ignorer (publicité, spam).

Réutilise les briques qui existent déjà au lieu de les réinventer :

| Brique | Où la trouver |
|---|---|
| Assistant email (Gmail Trigger, filtre IF des vrais clients, Claude, brouillon dans le fil, alerte Telegram, parsing JSON avec try/catch) | n8n, décrit dans `context/CONTEXT.md` et `agence-ia/offres/assistant-email.md` |
| Assistant WhatsApp avec CRM | `workflows/n8n-as-code/WhatsApp Assistant IA - V2 avec CRM.workflow.ts` |
| Rappel J-1, suivi après rendez-vous, fidélité J+30, client inactif 60 jours, anniversaire | `workflows/n8n-as-code/01` à `05` |
| Prospection Google Places vers Notion avec qualification par Claude | n8n « prospezione hotel-ristoranti Rimini V1 » |
| Collecte d'avis et réponses aux avis | Climbo en marque blanche (ne pas le reconstruire dans n8n) |

## Étape 5 · Évaluer le coût et l'effort

- **Coûts mensuels de fonctionnement**, poste par poste : tokens Claude (estimés à partir du volume), WhatsApp Business (conversations facturées par Meta, fenêtre de 24 h, modèles de message validés pour écrire en premier), SMS, hébergement n8n (`n8n.freelancerai.eu`, déjà payé). Les tarifs des fournisseurs se vérifient en ligne le jour même, avec la date de vérification, jamais de mémoire.
- **Accès à obtenir du client** : comptes, partage sûr des mots de passe, numéro WhatsApp Business, vérification Meta.
- **Effort** : jours de construction et de test.
- **Prix** : pars de `agence-ia/marque/offers_cta.md` et `agence-ia/offres/grille-tarifaire.md`. Attention, la grille a été écrite pour l'ancienne niche (cabinets) : signale l'écart au lieu de recopier un prix qui ne colle pas. Le prix final se décide avec Hatem.

## Étape 6 · Livrer

1. **Spec interne en français** dans `agence-ia/automations/<etablissement>/spec.md` (dossier en minuscules avec tirets).
2. **Résumé client en italien**, si demandé : une demi-page pour le titulaire, Lei, zéro jargon, un seul appel à l'action, selon `agence-ia/marque/skill-automaia-voce/SKILL.md`. Pour une proposition complète, remplis `agence-ia/offres/modello-proposta.md`.
3. **Points à clarifier** : les questions ouvertes à poser au client avant de construire.

Termine en donnant à Hatem **une seule prochaine action** (par exemple : « poser les 3 questions ouvertes au titulaire » ou « construire l'étape 1 dans n8n avec n8n-architect »).

## Checklist avant de livrer

- [ ] Chaque condition a sa branche « sinon ».
- [ ] Chaque étape qui peut échouer a sa reprise et son alerte.
- [ ] Ce qui engage l'établissement passe par une validation humaine, ou la spec dit que le client a choisi l'envoi automatique.
- [ ] Données personnelles : liste, lieu de stockage, durée.
- [ ] Aucun chiffre sans source, aucun « testé » sans test réel.
- [ ] Au moins 5 cas de test.
- [ ] Questions ouvertes listées.
- [ ] Rien sur l'employeur de Hatem.
- [ ] Aucun tiret long dans les textes.
