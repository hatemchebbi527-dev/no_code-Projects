# Guide d'audit d'automatisation (20 minutes)

> Questions en italien (Lei) pour l'« audit gratuito di 20 minuti » avec un titulaire d'hôtel ou de restaurant. Sous chaque question, en français, ce qu'elle doit t'apprendre.
> Règle : écouter plus que parler. Noter les mots exacts du titulaire, ils serviront dans la proposition (section « La situazione oggi » de `agence-ia/offres/modello-proposta.md`).
> Pas de démonstration ni de prix pendant l'audit : on comprend d'abord, on propose ensuite.

---

## 1. Ouverture (2 min)

« La ringrazio per il tempo. In questi 20 minuti vorrei capire come funziona oggi il Suo lavoro, dove perde più tempo, e dirLe con sincerità se posso esserLe utile oppure no. Va bene? »

→ Poser le cadre et rassurer : pas de vente forcée.

## 2. La giornata tipo (5 min)

1. « Mi racconta una giornata tipo in alta stagione? Chi si occupa di cosa? »
   → Qui fait quoi, taille réelle de l'équipe, moments de rush.
2. « C'è un compito che fa tutti i giorni e che vorrebbe non dover più fare? »
   → La douleur n°1, dans ses mots.
3. « Più o meno, quanto tempo Le porta via ogni settimana? »
   → Le seul chiffre de temps qu'on pourra citer, toujours « d'après le titulaire ».

## 3. Prenotazioni e richieste (5 min)

4. « Come Le arrivano le richieste di prenotazione? Email, WhatsApp, telefono, sito, Booking? Quale canale pesa di più? »
   → Canaux et volumes.
5. « Cosa succede a una richiesta che arriva alle undici di sera? Chi risponde, e quando? »
   → Demandes perdues hors horaires : le cœur de l'Assistente Prenotazioni 24/7.
6. « In che lingue Le scrivono gli ospiti? »
   → Langues à couvrir (souvent italien, anglais, allemand).
7. « Usa un programma per gestire le prenotazioni? Quale? »
   → Faisabilité technique : accès API, export, ou saisie manuelle.

## 4. Comunicazioni con gli ospiti (3 min)

8. « Prima dell'arrivo o dopo la partenza, manda dei messaggi agli ospiti? Conferme, promemoria, auguri? »
   → Rappels et relances existants ou absents.
9. « Le fanno spesso le stesse domande? Quali? »
   → Parking, horaires, animaux, petit déjeuner, plage : la base d'une FAQ automatique.

## 5. Recensioni (2 min)

10. « Oggi chi risponde alle recensioni su Google e TripAdvisor? »
    → Passerelle vers l'offre Reputazione & Visibilità. Ne pas la présenter ici, juste noter.

## 6. Priorità e limiti (2 min)

11. « Se potesse risolvere una sola cosa prima della prossima stagione, quale sceglierebbe? »
    → La priorité du client, qui devient le quick win si le score le permet.
12. « C'è qualcosa che non vorrebbe mai affidare a un sistema automatico? »
    → Les limites : ce qui reste humain dans la spec.

## 7. Chiusura (1 min)

« Grazie, ora ho un quadro chiaro. Le preparo una proposta di una pagina con una sola soluzione, quella più utile per Lei, e gliela mando entro {{giorno}}. Le va bene? »

→ Un seul pas suivant, et une date qu'on tient.

---

## Après l'audit

1. Recopier les réponses dans la fiche du prospect (CRM Notion « CRM Hotel e Ristoranti ») et passer son statut à jour.
2. Relancer la skill `conception-automatisation` avec ces notes : l'étape 1 est faite, on part de l'étape 2.
