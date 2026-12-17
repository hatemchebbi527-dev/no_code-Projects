---
name: ffmpeg
description: Traite des fichiers vidéo et audio existants avec FFmpeg et ffprobe. Couvre l'inspection d'un fichier, l'export vertical 1080x1920 pour Instagram, TikTok, Facebook et LinkedIn, la compression, la découpe, l'assemblage de clips, l'extraction de l'audio, la normalisation du volume, la musique sous la voix, les sous-titres incrustés, le logo AutomaIA en filigrane, les miniatures, les GIF et la vérification d'un fichier avant de l'envoyer à Zernio. Utilise cette skill dès que l'utilisateur veut convertir, couper, compresser, recadrer, assembler, sous-titrer ou vérifier une vidéo ou un son, même s'il ne dit pas « FFmpeg ». Pour créer une vidéo animée à partir de rien, utilise plutôt HyperFrames ou Remotion.
---

# FFmpeg (traitement vidéo et audio)

FFmpeg modifie des fichiers qui existent déjà. Il ne crée pas d'animation : pour ça, HyperFrames (`/hyperframes`) ou Remotion (`/remotion-best-practices`).

## Règles

- **Ne jamais écraser l'original.** Toujours écrire dans un nouveau fichier (`-final`, `-vertical`, `-court`...) et ajouter `-n` pour que FFmpeg refuse d'écraser un fichier existant. Ne supprime aucun fichier sans l'accord de l'utilisateur.
- **Inspecter avant, vérifier après.** `ffprobe` sur l'entrée pour connaître sa taille, sa durée et ses pistes, puis sur la sortie pour confirmer le résultat. N'annonce jamais qu'un export est bon sans l'avoir vérifié.
- **Format sûr pour les réseaux** : vidéo H.264 en `yuv420p`, audio AAC 48 kHz, `-movflags +faststart`. C'est le format que toutes les plateformes acceptent.
- **Expliquer en une phrase** ce que fait chaque commande avant de la lancer : l'utilisateur n'est pas technicien.
- Les fichiers vidéo restent hors de GitHub (`.gitignore` couvre `video/**/*.mp4`, `.mov`, `.webm` et l'audio). Range-les dans `video/`.

## Installation

Vérifie d'abord : `ffmpeg -version`. S'il manque, après l'accord de l'utilisateur :

- macOS : `brew install ffmpeg`
- Windows : `winget install Gyan.FFmpeg` (puis rouvrir le terminal)
- Linux : `sudo apt install ffmpeg`

## Inspecter un fichier

```bash
ffprobe -v error -show_entries format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,channels -of default=noprint_wrappers=1 entree.mp4
```

Donne la durée en secondes, la taille en octets, puis pour chaque piste le codec, la résolution, les images par seconde (`30/1` = 30 i/s) et le format de couleur.

## Recettes

Les réglages d'encodage communs à toutes les recettes vidéo (appelés ENCODAGE plus bas) :

```bash
-c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 128k -ar 48000 -movflags +faststart
```

`-crf` règle la qualité : 18 très bonne, 20 par défaut, 23 plus léger, 28 pour WhatsApp ou un email.

### 1. Export vertical 1080x1920 pour les réseaux

Remplir l'écran (recadre les bords, pour une vidéo filmée à l'horizontale avec le sujet au centre) :

```bash
ffmpeg -n -i entree.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30" -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 128k -ar 48000 -movflags +faststart sortie-vertical.mp4
```

Garder toute l'image avec des bandes bleu nuit AutomaIA (`#0F2A4A`) en haut et en bas :

```bash
ffmpeg -n -i entree.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=0x0F2A4A,setsar=1,fps=30" -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 128k -ar 48000 -movflags +faststart sortie-vertical.mp4
```

Pour décaler le recadrage (sujet à gauche ou à droite), remplace `crop=1080:1920` par `crop=1080:1920:X:0`, où X est la position du bord gauche en pixels.

### 2. Couper un extrait

Précis à l'image près (réencode) :

```bash
ffmpeg -n -ss 00:00:05 -to 00:00:35 -i entree.mp4 ENCODAGE extrait.mp4
```

Rapide sans réencoder (`-c copy`), mais la coupe tombe sur l'image clé la plus proche, donc parfois une ou deux secondes plus tôt : à n'utiliser que pour un brouillon.

### 3. Assembler plusieurs clips

Si les clips ont la même taille, les mêmes i/s et les mêmes codecs (par exemple tous sortis de la recette 1), crée `liste.txt` :

```
file 'clip1.mp4'
file 'clip2.mp4'
```

puis :

```bash
ffmpeg -n -f concat -safe 0 -i liste.txt -c copy assemblage.mp4
```

Sinon, passe d'abord chaque clip par la recette 1 pour les mettre au même format, puis assemble.

### 4. Extraire l'audio

```bash
ffmpeg -n -i entree.mp4 -vn -c:a libmp3lame -q:a 2 audio.mp3
```

Pour une transcription avec Whisper (mono, 16 kHz, le format qu'il attend) :

```bash
ffmpeg -n -i entree.mp4 -vn -ac 1 -ar 16000 audio-whisper.wav
```

### 5. Normaliser le volume

Niveau courant sur les réseaux sociaux (-14 LUFS), pour que la vidéo ne soit ni trop faible ni saturée :

```bash
ffmpeg -n -i entree.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 128k -ar 48000 -movflags +faststart sortie-volume.mp4
```

### 6. Musique de fond sous la voix

La musique à 12 % du volume, coupée à la fin de la vidéo, avec un fondu de sortie de 2 secondes (remplace 28 par la durée de la vidéo moins 2) :

```bash
ffmpeg -n -i video.mp4 -stream_loop -1 -i musique.mp3 -filter_complex "[1:a]volume=0.12,afade=t=out:st=28:d=2[m];[0:a][m]amix=inputs=2:duration=first:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 128k -ar 48000 -movflags +faststart video-musique.mp4
```

N'utilise qu'une musique libre de droits (bibliothèque de la plateforme, Pixabay, musique générée avec la skill `media-use`).

### 7. Sous-titres incrustés

À partir d'un fichier `.srt` (voir la skill `whisper`), texte blanc contour bleu nuit, en bas avec une marge pour ne pas être caché par les boutons des réseaux :

```bash
ffmpeg -n -i video.mp4 -vf "subtitles=sous-titres.srt:force_style='FontName=Montserrat,FontSize=11,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H004A2A0F,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=90'" ENCODAGE video-sous-titres.mp4
```

`FontSize` et `MarginV` se comptent sur une hauteur de référence de 288 : `FontSize=11` donne un texte d'environ 70 px sur une vidéo 1920 de haut, `MarginV=90` le place à environ un tiers du bas, au-dessus des boutons des réseaux. Les couleurs se notent `&H00BBVVRR` (bleu, vert, rouge à l'envers) : `#0F2A4A` devient `&H004A2A0F`, le teal `#16B8A6` devient `&H00A6B816`. Si la police Montserrat n'est pas installée, une police par défaut la remplace.

Pour des sous-titres animés mot à mot, utilise plutôt HyperFrames ou Remotion.

### 8. Logo en filigrane

Logo de 260 px de large, en haut à droite, à 40 px des bords :

```bash
ffmpeg -n -i video.mp4 -i agence-ia/marque/logo-automaia-navy.png -filter_complex "[1:v]scale=260:-1[logo];[0:v][logo]overlay=W-w-40:40" -c:a copy -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -movflags +faststart video-logo.mp4
```

Choix du fichier, dans `agence-ia/marque/` :

- `logo-automaia-navy.png` : cartouche bleu nuit, texte blanc. Lisible sur toutes les vidéos, c'est le choix par défaut.
- `logo-automaia.png` : fond transparent, texte bleu nuit. Seulement sur une vidéo claire.
- `logo-automaia-white.png` : cartouche blanc. Sur une vidéo sombre, si un rectangle clair ne gêne pas.
- `logo-automaia-icon-white.png` : l'horloge seule sur fond blanc, pour un petit coin discret.

### 9. Miniature et planche d'aperçu

Une image à 3 secondes :

```bash
ffmpeg -n -ss 3 -i video.mp4 -frames:v 1 -q:v 2 miniature.jpg
```

Une planche de 12 images (une toutes les 5 secondes), pratique pour montrer le contenu d'une vidéo d'un coup d'œil :

```bash
ffmpeg -n -i video.mp4 -vf "fps=1/5,scale=320:-1,tile=4x3" -frames:v 1 planche.jpg
```

### 10. GIF léger

```bash
ffmpeg -n -ss 2 -t 4 -i video.mp4 -vf "fps=12,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse" animation.gif
```

### 11. Accélérer ou ralentir

Accélérer x1,25 (image et son) :

```bash
ffmpeg -n -i video.mp4 -filter_complex "[0:v]setpts=PTS/1.25[v];[0:a]atempo=1.25[a]" -map "[v]" -map "[a]" ENCODAGE video-rapide.mp4
```

`atempo` accepte de 0,5 à 2 par étape.

### 12. Repérer les silences

```bash
ffmpeg -i video.mp4 -af "silencedetect=noise=-35dB:d=0.6" -f null - 2>&1 | grep silence_
```

Donne le début et la fin de chaque silence de plus de 0,6 s. Sers-t'en pour proposer des coupes (recette 2), puis montre la liste à l'utilisateur avant de couper.

## Avant de programmer sur Zernio

Vérifie la vidéo finale avec la commande d'inspection : codec `h264`, `yuv420p`, 1080x1920, 30 i/s, audio `aac`, et une durée cohérente avec le script. Puis, si le connecteur Zernio est disponible, valide le fichier avec son outil `validate_media`. Les limites de durée et de poids changent selon les plateformes : ne les cite pas de mémoire, laisse Zernio les vérifier.

## Erreurs fréquentes

| Message | Cause et solution |
|---|---|
| `File 'x' already exists. Exiting.` | Normal avec `-n` : choisis un autre nom de sortie. |
| `height not divisible by 2` | Ajoute `scale=trunc(iw/2)*2:trunc(ih/2)*2` en fin de `-vf`. |
| `Unable to find a suitable output format` | Il manque l'extension du fichier de sortie (`.mp4`). |
| `Stream map '0:a' matches no streams` | La vidéo n'a pas de son : retire la partie audio ou ajoute une musique. |
| Vidéo noire ou illisible sur téléphone | Manque `-pix_fmt yuv420p` : refais l'export avec ENCODAGE. |
| `No such filter: 'subtitles'` | FFmpeg compilé sans libass : installe la version complète (Homebrew, Gyan). |
