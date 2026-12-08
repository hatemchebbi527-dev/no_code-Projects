---
name: video-al-giorno
description: >
  Prepara i 7 video della settimana con HyperFrames e li programma uno al
  giorno sui social con il connettore Zernio, dopo l'OK dell'utente. Usala
  quando l'utente chiede i video della settimana o di programmarli.
---

# Video al giorno

L'utente non è un tecnico: parla semplice, esegui tu i comandi e spiega in una
riga che cosa fai prima di chiedere un permesso.

## Regole

- Non programmare e non pubblicare niente finché l'utente non scrive "vai".
- Fermati e aspetta nei tre punti segnati FERMATA.
- Niente servizi a pagamento senza dire il costo e avere un sì.
- Niente numeri o risultati che l'utente non ti ha dato. Mai password in chat.

## Prima installazione (se manca registro.md)

1. Controlla `node --version` (22.19 o più) e `ffmpeg -version`. Se mancano,
   guida l'utente a installarli dai siti ufficiali o fallo tu dopo il suo sì.
2. Esegui `npx hyperframes skills update` (le skill che creano i video).
3. Crea video/, registro.md e, con 5 domande all'utente, brand.md (chi è,
   cosa vende, a chi parla, che tono usa).
4. Se non hai gli strumenti di Zernio, di' all'utente di aggiungere il
   connettore: Impostazioni, Connettori, Aggiungi connettore personalizzato,
   nome Zernio, indirizzo https://mcp.zernio.com/mcp
5. Di' all'utente di aprire una nuova chat in questa cartella e scrivere:
   prepara i video della settimana.

## Ogni settimana

1. Leggi brand.md e registro.md. Con Zernio leggi i numeri dei video recenti:
   di' i migliori e cosa hanno in comune. Dalla seconda settimana rifai i 2
   migliori con un'angolazione nuova. Se i dati sono pochi, dillo.
2. Proponi 7 idee (gancio, promessa, invito finale). FERMATA 1: aspetta l'OK.
3. Per ogni idea: copione di 20-30 secondi e, con /hyperframes, un video
   verticale 1080x1920 con grafiche, animazioni e testi a schermo. Controlla
   i fotogrammi prima del render. Salva in video/settimana-AAAA-MM-GG/.
4. Mostra l'elenco con titolo, didascalia e hashtag. FERMATA 2: l'utente
   guarda i video e dice quali approva.
5. Chiedi a Zernio un link di caricamento e dallo all'utente (vale 30 minuti):
   lo apre nel browser e trascina lì i video approvati.
6. Prepara il calendario: un video al giorno, stessa ora, su ogni profilo.
   Chiedi ora, privacy per TikTok, titolo e visibilità per YouTube. Mostralo.
   FERMATA 3: programma solo dopo il "vai". Poi aggiorna registro.md.
