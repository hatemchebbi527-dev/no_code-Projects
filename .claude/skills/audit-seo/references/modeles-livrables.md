# Modèles de livrables

Exemple réel complet : `agence-ia/seo/automa-ia.net-audit/FULL-AUDIT-REPORT.md` et `ACTION-PLAN.md`.

## FULL-AUDIT-REPORT.md (français)

```markdown
# Audit SEO · <domaine>

> Audit du <date>, méthode du plugin claude-seo v<version> (/seo audit, page, geo, local).
> Type d'activité détecté : <entreprise locale à zone desservie | commerce | site vitrine…>

## Verdict
**Score SEO : <N>/100** (<catégories non mesurées, s'il y en a>).
<2 à 4 phrases : ce qui va bien, LE problème qui bloque le reste, le deuxième frein.>

## Couverture et limites
| Source | Statut |
|---|---|
| <n> pages du sitemap | Analysées |
| PageSpeed / Core Web Vitals | Mesuré ou **Non mesuré** (raison) |
| Search Console, GA4, backlinks | … |

## Score par catégorie
| Catégorie | Poids | Score | Résumé |

## Constats et corrections
### <Gravité> · <Titre>
- **Preuve** : <ce qui a été observé, avec URL, code HTTP ou extrait>
- **Correction** : <quoi, où>  ← ajouter « · corrigé dans le code » si c'est fait
- **Vérifier** : <commande ou contrôle qui prouve la correction>

## Faux positifs écartés
## Fichiers modifiés (mode site AutomaIA)
```

Gravités : **Critique** (bloque l'indexation ou envoie des signaux contradictoires sur tout le site), **Haute** (pèse nettement sur le classement), **Moyenne** (optimisation), **Basse** (confort).

## ACTION-PLAN.md (français)

```markdown
# Plan d'action SEO · <domaine>
Une tâche à la fois, dans cet ordre. Cocher au fur et à mesure.

## Semaine 1 · Corrections critiques
- [ ] **1. <Tâche>** · <Code | Hébergement | Hors site> · <durée>
  <Étapes courtes.>
  Vérifier : <contrôle>

## Semaines 2 à 3 · Impact fort
## Mois 2 · Contenu et autorité
## Recontrôle à 30 jours (vers le <date>)
```

## REPORT-VISIBILITA.md (mode prospect, italien)

Ton : celui de `agence-ia/marque/brand_voice.md`, c'est-à-dire clair, rassurant, concret, honnête, vouvoiement « Lei » avec majuscule, zéro jargon (« scheda Google », pas « GBP »).

```markdown
# Report di visibilità · <Nome struttura>
<data> · preparato da AutomaIA

## In breve
<3 frasi: come La trovano oggi i clienti, il punto più urgente, cosa si può guadagnare.>

## I 3 punti da sistemare per primi
1. **<Problema>**: <cosa vede il cliente, perché costa prenotazioni>. <Cosa fare.>
2. …
3. …

## Cosa funziona già
- …

## Cosa farebbe AutomaIA
<Collegare ai servizi reali (Automa Risposte, Social, Ricerca) senza promettere posizioni o numeri.>

## Note
Dati raccolti il <data> dalle pagine pubbliche del sito. Nessun accesso a Google Search Console o alle statistiche della struttura.
```

Ne promets jamais une position Google ni un nombre de réservations. Ne cite que ce qui a été observé.
