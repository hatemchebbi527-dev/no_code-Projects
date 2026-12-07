---
name: copywriting-site
description: "Écrit, réécrit ou relit les textes d'un site ou d'une landing page pour qu'ils fassent passer le visiteur à l'action. Couvre le titre principal, le sous-titre, les sections, les preuves, les objections, la FAQ, les appels à l'action, les textes de formulaire et les messages de confirmation. Deux modes : pages du site AutomaIA (automa-ia.net, en italien, voix AutomaIA, textes dans messages/*.json) et site d'un client (hôtel, restaurant, commerce de la Riviera, écrit pour ses propres clients en italien, anglais ou allemand). Utilise cette skill dès que l'utilisateur parle de texte de site, de page d'accueil, de landing page, de page d'offre, de hero, de CTA, de FAQ, d'une page qui ne convertit pas, ou du contenu d'un site client, même sans dire « copywriting ». Les posts et messages de prospection relèvent de la skill automaia-voce, le référencement technique de audit-seo."
---

# Copywriting de site (méthode AutomaIA)

Cette skill écrit des pages qui font passer le visiteur à l'action. Elle reprend la méthode du subagent `landing-page-copywriter` de VoltAgent (licence MIT), réécrite pour AutomaIA et ses clients de la Riviera.

| Mode | Lecteur | Langue | Voix | Où vit le texte |
|---|---|---|---|---|
| **AutomaIA** | titulaires d'hôtels et de restaurants | italien (Lei), puis anglais et français | AutomaIA : `agence-ia/marque/skill-automaia-voce/SKILL.md` | `agence-ia/site/automaia-web/messages/it.json`, `en.json`, `fr.json` |
| **Client** | les clients de l'établissement (touristes, familles, habitués) | italien, anglais, allemand selon sa clientèle | celle de l'établissement | fichiers du projet client, ou document à livrer |

Demande le mode et la page seulement s'ils ne ressortent pas de la demande.

## Principes

- **Une page, un objectif, un appel à l'action.** Le même CTA peut revenir plusieurs fois, avec les mêmes mots. Jamais deux actions concurrentes.
- **Le problème du lecteur d'abord, la solution ensuite, la technologie jamais.**
- **Faits vérifiés seulement.** Aucun avis, note, nombre de clients, récompense, prix, distance ou délai sans source (fichiers de marque, tableau de bord réel, informations du client). Pas de « il migliore di Rimini ». S'il manque une preuve, écris `[preuve à fournir : ...]` au lieu de l'inventer.
- **Crédible avant d'être enthousiaste** : pas de survente, pas de fausse urgence (« ultime camere » seulement si c'est vrai).
- **Lisible sur téléphone** : phrases courtes, un paragraphe par idée, titre principal compris en 5 secondes sur un écran de 375 px.
- **Règles du workspace (CLAUDE.md)** : explications à Hatem en français, une seule tâche à la fois, aucune modification du site avant son accord sur le texte, pas de tirets longs.

## Étape 1 · Le brief

Lis d'abord :
- **Mode AutomaIA** : la skill de voix (`agence-ia/marque/skill-automaia-voce/SKILL.md`), `agence-ia/marque/offers_cta.md`, et le texte actuel de la page dans `messages/it.json`.
- **Mode client** : tout ce que le client a fourni (site actuel, fiche Google, brochure, menu, notes de rendez-vous).

Le brief tient en 7 points. Demande ce qui manque, sans rien inventer :

1. **La page** : laquelle, et son rôle (accueil, page d'offre, page de capture, à propos, contact).
2. **Le lecteur** : qui arrive, d'où (recherche Google, QR code, post Instagram, email de prospection), avec quelle question en tête.
3. **L'action unique** : demander le report, réserver en direct, appeler, écrire sur WhatsApp.
4. **La promesse** : le résultat concret pour le lecteur.
5. **Les preuves disponibles** : vraies, avec leur source.
6. **Les objections** : ce qui le fait hésiter. Pour AutomaIA, pars de `agence-ia/offres/obiezioni-risposte.md` (version hôtels, avec la liste des faits qu'on a le droit d'affirmer).
7. **Les contraintes** : longueur, mots-clés à garder, mentions légales.

## Étape 2 · La structure

Choisis la structure adaptée dans `references/structures-pages.md` (page d'offre ou de capture AutomaIA, « Chi sono », site d'hôtel, site de restaurant). Pour une page nouvelle, présente d'abord le plan : une ligne par section avec son rôle. Pour une réécriture, garde la structure existante sauf si elle freine l'action, et dis pourquoi.

## Étape 3 · Écrire

**Titre principal (H1).** Propose 3 variantes construites différemment, puis recommande-en une avec la raison :
- bénéfice direct (« Più recensioni a 5 stelle, ogni settimana ») ;
- scène du quotidien (« Sabato sera, una recensione da 2 stelle. Chi risponde? ») ;
- question qui touche la douleur ;
- avant / après ;
- lecteur nommé (« Per hotel e ristoranti della Riviera »).

Test des 5 secondes : avec seulement le titre et le sous-titre, le lecteur sait-il ce qu'on propose, pour qui, et quoi faire ?

**Appels à l'action.** Un verbe d'action et ce qu'on obtient (« Richieda il Suo report gratuito », jamais « Invia »). Un premier pas léger (report, démo de 15 minutes) plutôt qu'un engagement lourd. Sous le bouton, une ligne qui dit ce qui se passe après le clic (délai, gratuité, sans engagement), seulement si c'est vrai.

**Preuves.** Juste avant ou à côté des CTA : capture de tableau de bord, avant/après d'une fiche Google, démonstration, témoignage réel avec accord. Tant qu'il n'y a pas de client : le client de démonstration Manuvo, la proximité (« siamo a Rimini, posso passare da Lei »), la conformité (jamais de faux avis), la connaissance du métier de l'intérieur (sans citer l'employeur).

**Objections.** Une section ou une FAQ avant le dernier CTA. Pour chaque objection : accueillir, ramener au bénéfice, rassurer (contrôle, simplicité, données protégées). Objections fréquentes des titulaires : « non ho tempo », « costa troppo », « le recensioni non si possono influenzare », « Booking basta », « è complicato », « e se rispondono male ai miei clienti? » (réponse : les réponses délicates, c'est le titulaire qui les décide).

**Textes de formulaire.** Libellés clairs, aide sous les champs qui peuvent bloquer, messages d'erreur qui disent quoi corriger (jamais un simple « errore »), message de confirmation qui annonce la suite. En Lei pour AutomaIA.

**Référencement, sans sacrifier la lecture.** Une seule H1, des H2 qui se comprennent seuls, le mot-clé local placé naturellement (« hotel Rimini », « ristorante Riccione »), balise title de 60 caractères maximum, meta description de 155 maximum. L'audit technique reste le travail de la skill audit-seo.

## Étape 4 · Relire

Pour une page existante, livre un tableau classé du changement le plus utile au moins utile, en indiquant ceux qui sont essentiels :

| Section | Texte actuel | Proposition | Pourquoi |
|---|---|---|---|

Checklist avant de livrer :

- [ ] Le titre passe le test des 5 secondes.
- [ ] Un seul objectif et un seul CTA, répété à l'identique si besoin.
- [ ] Chaque chiffre, avis ou promesse a une source, sinon un `[preuve à fournir]`.
- [ ] Les objections sont traitées avant le dernier CTA.
- [ ] Phrases courtes, page lisible sur téléphone.
- [ ] Mode AutomaIA : la checklist de la skill automaia-voce est respectée (Lei, zéro jargon, rien sur la taille de l'établissement ni sur l'employeur).
- [ ] Title et meta description dans les limites.
- [ ] Aucun tiret long.

## Étape 5 · Appliquer sur automa-ia.net

Seulement après l'accord de Hatem sur le texte :

1. Modifie les clés de la page dans `agence-ia/site/automaia-web/messages/it.json`. Les textes ne sont pas dans `lib/content.js` : le README du site est périmé sur ce point.
2. Mets à jour les mêmes clés dans `en.json` et `fr.json` (traduction fidèle, même structure), sinon la page affiche des trous dans ces langues.
3. Vérifie que les trois fichiers restent du JSON valide avec exactement les mêmes clés :

```bash
cd agence-ia/site/automaia-web && python3 - <<'EOF'
import json
def keys(d, p=""):
    out = set()
    for k, v in d.items():
        out |= keys(v, p + k + ".") if isinstance(v, dict) else {p + k}
    return out
f = {l: json.load(open(f"messages/{l}.json")) for l in ("it", "en", "fr")}
ref = keys(f["it"])
for l in ("en", "fr"):
    diff = ref ^ keys(f[l])
    print(l, "OK" if not diff else sorted(diff))
EOF
```

4. Si le titre ou la description de la page changent, mets aussi à jour la section `metadata` des trois fichiers.
5. Le site est déployé par Vercel : rien n'est mis en ligne tant que Hatem n'a pas décidé du commit et du push.
