# Stand NFC pour avis clients (Climbo)

Supports pour collecter les avis via NFC + QR, à revendre dans l'offre AutomaIA/Climbo (hôtellerie/restauration Rimini).

## Fichiers

- **Climbo_chevalet_recensioni.pdf** : chevalet de table A6 « Com'è andata? » (italien), zone tap NFC + QR. À personnaliser par client : nom/logo (`[ Nome dell'attività ]`) et le QR (placeholder actuel ; remplacer par le vrai lien d'avis Climbo du client).
- **Climbo_fiche_NFC.pdf** : fiche A4 matériel + programmation (quelle puce, où acheter, comment écrire le lien avec NFC Tools).
- **chevalet-source.html** / **fiche-source.html** : sources HTML (polices et QR placeholder embarqués en base64) pour régénérer ou modifier les PDF via un navigateur (impression PDF, format A6 / A4).

## Rappels clés

- Puce recommandée : **NTAG215** (NXP), vierge/réinscriptible. Éviter Mifare Classic (mal lue par iPhone).
- Toujours garder le **QR en complément** du NFC (compatibilité 100%).
- Programmation : appli **NFC Tools** → Écrire → URL → coller le lien d'avis Climbo → approcher la puce.
- Coller la puce au dos du chevalet, derrière la zone « Tocca qui ». Éviter le métal (ou puce on-metal).

## Kit démo Manuvo (11/12/2026)

- **Chevalet** : `Climbo_chevalet_manuvo.pdf` (source `chevalet-manuvo.html`), QR vers `https://portal.automa-ia.net/review/#/manuvo`, vérifié au téléphone.
- **Règle** : fixer l'URL personnalisée du client dans Climbo (Richieste > Link > URL personalizzato) **avant** d'imprimer le QR ou de programmer la puce.
- **Achats (Amazon.it, prix relevés le 11/12/2026)** :
  - Présentoirs : QWORK 6 porta menu A6 acrylique, 13,98 € (https://www.amazon.it/dp/B0D1C3FF75)
  - Puces : 30 adesivi NFC NTAG215 504 byte, 9,99 € (https://www.amazon.it/dp/B0CSD48NKG)
  - Variante pour un comptoir métallique : puces anti-métal NTAG215 (ex. https://www.amazon.it/dp/B0G6KNFVKH, 10 pcs 8,99 €)
- **Impression** : `Climbo_chevalet_manuvo_stampa_A4.pdf` = 2 chevalets par A4 paysage, **face italienne à gauche, face anglaise à droite** (`chevalet-manuvo-en.html`, `Climbo_chevalet_manuvo_en.pdf`), fond perdu 3 mm + traits de coupe (aperçu `apercu-stampa-A4.png`). Régénérer pour un client : `python3 impose_a4.py Climbo_chevalet_<client>.pdf Climbo_chevalet_<client>_stampa_A4.pdf "<Nom>" [Climbo_chevalet_<client>_en.pdf]`. Imprimer à 100 % (dimensione reale), carta 250-300 g opaca, couper sur les traits.

## Programmer une puce (NFC Tools, gratuit)

1. Téléphone : NFC activé (Android : Impostazioni > Connessioni > NFC ; iPhone : toujours actif, XS ou plus récent).
2. NFC Tools > **Write** > **Add a record** > **URL / URI** > préfixe `https://` > `portal.automa-ia.net/review/#/<url-client>` > OK.
3. **Write** (environ 50 octets sur 504) > approcher le dos du téléphone de la puce (zone caméra sur iPhone, centre du dos sur Android) > « Write complete ».
4. Test : écran déverrouillé, approcher le téléphone > notification > la page d'avis s'ouvre. Tester aussi avec un 2e téléphone (iPhone + Android).
5. Coller la puce au dos de la carte, derrière le centre de l'hexagone « Tocchi qui », puis glisser dans le présentoir et retester à travers l'acrylique.
6. Verrouillage (**Other > Lock tag**, irréversible) : jamais sur le stand démo ; sur un stand client seulement après test réussi et URL définitive (empêche qu'un tiers réécrive la puce).
