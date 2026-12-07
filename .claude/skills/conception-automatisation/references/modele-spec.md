# Modèle de spécification d'automatisation

> À copier dans `agence-ia/automations/<etablissement>/spec.md` et à remplir.
> Les exemples entre parenthèses ou dans le bloc YAML illustrent le niveau de détail attendu : ils ne sont pas des choix par défaut.
> Une case qu'on ne sait pas remplir reste vide avec « à clarifier » et rejoint la section 11.

---

# Spec · {{Nom de l'automatisation}} · {{Établissement}}

**Statut :** brouillon / validée par le client / construite / testée en réel
**Date :** {{AAAA-MM-JJ}} · **Source :** {{notes d'audit du ..., appel du ...}}

## 1. Objectif

Une phrase : déclencheur, résultat, pour qui.
(Exemple : « Chaque demande de réservation reçue par email reçoit un brouillon de réponse dans la langue du client en moins de 5 minutes, que le titulaire valide en un clic. »)

## 2. Situation actuelle

Tableau de l'étape 2 de la skill, puis la douleur dans les mots du titulaire.

| # | Étape | Qui | Outil | Temps | Problème |
|---|---|---|---|---|---|

## 3. Périmètre

- **Inclus :**
- **Exclu volontairement :**
- **Phase 2, plus tard :**

## 4. Déroulé

Chaque étape avec sa suite en cas de succès, sa suite en cas d'erreur, et sa validation humaine s'il y en a une.

```yaml
declencheur: nouvel email dans le libellé Gmail "Prenotazioni"
etapes:
  filtrer:
    action: garder les vraies demandes (node IF), ignorer publicités et newsletters
    si_vrai: extraire
    sinon: fin, rien n'est fait
  extraire:
    action: Claude extrait dates, nombre de personnes, langue, demandes spéciales (JSON)
    si_ok: verifier_infos
    si_erreur:
      reprise: { essais: 2, delai: 1 min }
      apres_echec: alerte_telegram
  verifier_infos:
    condition: dates ET nombre de personnes présents
    si_vrai: brouillon
    sinon: brouillon_demande_precisions
  brouillon:
    action: brouillon de réponse dans le fil Gmail, dans la langue du client
    validation_humaine: titulaire, délai à clarifier
    sans_reponse: rappel Telegram au titulaire, jamais d'envoi automatique
  alerte_telegram:
    action: message à Hatem avec le lien vers l'exécution n8n en erreur
```

## 5. Règles métier

| Situation | Règle | Source |
|---|---|---|
| (Date complète) | | à clarifier |
| (Demande de groupe) | | |

## 6. Erreurs et reprises

| Étape | Ce qui peut échouer | Reprise | Plan B | Alerte |
|---|---|---|---|---|

## 7. Compensation

| Si cette étape échoue... | ...après celle-ci | Action pour revenir à un état cohérent |
|---|---|---|

## 8. Validation humaine

| Où | Qui | Délai | Sans réponse |
|---|---|---|---|

## 9. Données personnelles

| Donnée | Pourquoi | Stockée où | Durée |
|---|---|---|---|

## 10. Coûts mensuels estimés

| Poste | Hypothèse de volume | Coût | Tarif vérifié le |
|---|---|---|---|

Effort de construction et de test : {{X jours}}.

## 11. Cas de test

| # | Entrée | Résultat attendu | Statut |
|---|---|---|---|
| 1 | Cas normal | | à tester |
| 2 | Cas limite | | à tester |
| 3 | Autre langue | | à tester |
| 4 | Panne (API, quota, connexion) | | à tester |
| 5 | Message à ignorer | | à tester |

## 12. Points à clarifier avec le client

-

## 13. Prochaine action

Une seule.
