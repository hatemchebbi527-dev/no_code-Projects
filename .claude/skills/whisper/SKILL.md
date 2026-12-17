---
name: whisper
description: Transcrit la parole d'un fichier audio ou vidéo avec Whisper, en local, et produit un texte ou des sous-titres SRT ou VTT. Couvre le choix de l'outil (transcription HyperFrames, script faster-whisper fourni, CLI openai-whisper), la langue (italien, français, anglais), la taille du modèle, la préparation du son avec FFmpeg, la correction des noms propres, les phrases inventées sur les silences et les données personnelles. Utilise cette skill dès que l'utilisateur veut transcrire une vidéo ou un enregistrement, créer des sous-titres, récupérer le texte d'un Reel, d'un appel ou d'une réunion, ou traduire une vidéo en anglais, même s'il ne dit pas « Whisper ».
---

# Whisper (transcription et sous-titres)

Whisper transforme la parole en texte horodaté. Le résultat sert à faire des sous-titres (skill `ffmpeg`, recette 7, ou HyperFrames et Remotion pour des sous-titres animés), à récupérer le script d'une vidéo ou à résumer un appel.

## Règles

- **Toujours fixer la langue** (`it` pour les vidéos AutomaIA, `fr`, `en`...). Sans langue, Whisper peut se tromper sur les premières secondes.
- **Jamais un modèle `.en` pour de l'italien ou du français** : ces modèles traduisent tout en anglais. Ne traduis que si l'utilisateur le demande.
- **Relire avant d'utiliser.** Une transcription n'est jamais publiée telle quelle : montre-la à l'utilisateur, avec les passages douteux signalés.
- **Données personnelles (RGPD).** Un appel ou une réunion avec un client ou un prospect se transcrit en local, avec l'accord des personnes enregistrées. Ne l'envoie jamais à un service en ligne sans l'accord explicite de l'utilisateur. Aucun enregistrement ni information de l'hôtel où travaille Hatem.
- **Ne jamais écraser** un fichier existant : nouveau nom de sortie.

## Choisir l'outil

1. **Dans un projet HyperFrames** : `npx hyperframes transcribe <fichier> --model small --language it --json`. Les règles de modèle et de langue sont dans `.claude/skills/hyperframes/references/captions.md` et la skill `media-use`. Le défaut `small.en` traduit en anglais : passe toujours `--model` et `--language`.
2. **Partout ailleurs (recommandé)** : le script fourni, basé sur faster-whisper, plus rapide et plus léger que la version d'origine :

   ```bash
   pip install -U faster-whisper
   python .claude/skills/whisper/scripts/transcribe.py video/reel.mp4 --language it --model small --format srt --prompt "AutomaIA, Rimini, Riviera romagnola"
   ```

   Il écrit `video/reel.srt` à côté du fichier (ou le chemin donné avec `--output`). Formats : `srt`, `vtt`, `txt`, `json`. `--translate` traduit en anglais.
3. **CLI officielle openai-whisper**, si l'utilisateur la préfère (installation plus lourde, plusieurs Go avec PyTorch, et FFmpeg obligatoire) :

   ```bash
   pip install -U openai-whisper
   whisper video/reel.mp4 --model small --language it --task transcribe --output_format srt --output_dir video/
   ```

4. **Service en ligne** (connecteur ElevenLabs, outil `creative_transcribe_audio`) : seulement si l'utilisateur le demande, après lui avoir dit que ça consomme ses crédits et que le fichier part sur leurs serveurs. Jamais pour un appel client.

## Choisir le modèle

| Modèle | Usage |
|---|---|
| `base` | Test rapide, brouillon. Fautes fréquentes. |
| `small` | Défaut : bon équilibre pour une voix claire (Reel, voix off). |
| `medium` | Voix sur musique, accent marqué, son de téléphone. |
| `large-v3` | Meilleure qualité, mais lent sans carte graphique. Pour un texte qui doit être exact. |

Le premier lancement télécharge le modèle (de quelques centaines de Mo à environ 3 Go pour `large-v3`). Préviens l'utilisateur avant.

## Préparer le son

Whisper accepte directement une vidéo. Si le son est mauvais ou le fichier énorme, extrais d'abord un audio mono 16 kHz (skill `ffmpeg`, recette 4) :

```bash
ffmpeg -n -i video.mp4 -vn -ac 1 -ar 16000 audio-whisper.wav
```

## Vérifier le résultat

- **Phrases inventées sur les silences et la musique** : en italien, typiquement « Grazie per la visione », « Sottotitoli a cura di... », « Iscriviti al canale ». Supprime-les si personne ne les dit. Le script active déjà un filtre de silences (`vad_filter`) qui en évite la plupart.
- **Répétitions** : la même phrase plusieurs fois de suite, souvent en fin de fichier. À supprimer.
- **Noms propres** : AutomaIA, Rimini, noms d'établissements. Passe-les dans `--prompt` pour que Whisper les écrive bien, puis contrôle-les.
- **Sous-titres lisibles** : 2 lignes maximum par bloc, environ 40 caractères par ligne, au moins 1 seconde à l'écran. Redécoupe les blocs trop longs avant de les incruster.

## Limites de la session cloud

Dans une session Claude Code dans le cloud, le réseau peut bloquer le téléchargement des modèles (huggingface.co, serveurs d'OpenAI). Si l'installation ou le premier lancement échoue pour cette raison, fais la transcription dans une session Claude Desktop sur l'ordinateur de l'utilisateur.
