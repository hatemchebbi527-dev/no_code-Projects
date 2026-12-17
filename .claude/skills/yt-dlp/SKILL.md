---
name: yt-dlp
description: Télécharge une vidéo, son audio ou ses sous-titres à partir d'un lien (YouTube, Instagram, TikTok, Facebook, LinkedIn, Vimeo...) avec yt-dlp, dans le respect des droits d'auteur. Couvre la lecture des infos sans téléchargement, le meilleur MP4, un extrait seulement, l'audio en MP3, les sous-titres existants, les erreurs courantes et la suite (analyse avec reverse-any-video, transcription avec whisper, traitement avec ffmpeg). Utilise cette skill dès que l'utilisateur colle un lien vidéo et veut le récupérer, archiver ses propres vidéos publiées, analyser une vidéo de référence ou extraire le son ou les sous-titres d'une vidéo en ligne, même s'il ne dit pas « yt-dlp ».
---

# yt-dlp (télécharger une vidéo en ligne)

## Règles

- **Droits d'auteur d'abord.** Télécharge seulement :
  - les vidéos de l'utilisateur (ses comptes AutomaIA), pour les archiver ou les recycler ;
  - des vidéos libres de droits ou dont il a l'autorisation (un client qui fournit ses propres vidéos) ;
  - une vidéo d'un autre créateur **pour l'analyser en interne** (accroche, rythme, structure). On ne republie jamais sa vidéo, ni un extrait, ni sa musique, ni ses images dans une vidéo AutomaIA.
  En cas de doute, demande à l'utilisateur à qui appartient la vidéo avant de télécharger.
- **Pas d'aspiration en masse.** Une vidéo à la fois, ou une petite liste choisie (`--playlist-items`). Jamais une chaîne ou un profil entier sans demande explicite.
- **Pas de connexion à un compte.** N'utilise pas de cookies ni d'identifiants, sauf si l'utilisateur le demande pour son propre compte. Jamais de mot de passe dans la conversation.
- **Rangement** : dans `video/references/` (vidéos d'autres créateurs) ou `video/archives/` (vidéos AutomaIA). Les vidéos et l'audio restent hors de GitHub grâce au `.gitignore`.
- **Ne jamais écraser** : `--no-overwrites` est dans toutes les commandes ci-dessous.

## Installation

Vérifie : `yt-dlp --version`. S'il manque, après l'accord de l'utilisateur :

- macOS : `brew install yt-dlp`
- Windows : `winget install yt-dlp.yt-dlp`
- Partout avec Python : `pip install -U yt-dlp`

FFmpeg est nécessaire pour fusionner image et son et pour extraire l'audio (skill `ffmpeg`).

Les sites changent souvent : si un téléchargement échoue, mets d'abord yt-dlp à jour (`pip install -U yt-dlp`, `brew upgrade yt-dlp` ou `yt-dlp -U` selon l'installation).

## Commandes

### Lire les infos sans télécharger

```bash
yt-dlp --print "%(title)s | %(uploader)s | %(duration)s s | %(upload_date)s | %(view_count)s vues" "LIEN"
```

`--print` affiche les infos sans rien télécharger. À faire en premier : on vérifie que c'est la bonne vidéo et à qui elle appartient.

### Meilleure qualité en MP4

```bash
yt-dlp --no-overwrites --restrict-filenames -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b" --merge-output-format mp4 -o "video/references/%(uploader)s-%(id)s.%(ext)s" "LIEN"
```

Pour une vidéo AutomaIA, remplace `video/references/` par `video/archives/`.

### Un extrait seulement

De 0:10 à 0:40 :

```bash
yt-dlp --no-overwrites --restrict-filenames --download-sections "*00:00:10-00:00:40" -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b" --merge-output-format mp4 -o "video/references/%(uploader)s-%(id)s-extrait.%(ext)s" "LIEN"
```

### Audio seul en MP3

```bash
yt-dlp --no-overwrites --restrict-filenames -x --audio-format mp3 --audio-quality 0 -o "video/references/%(uploader)s-%(id)s.%(ext)s" "LIEN"
```

### Sous-titres existants, sans la vidéo

```bash
yt-dlp --no-overwrites --skip-download --write-subs --write-auto-subs --sub-langs "it,fr,en" --convert-subs srt -o "video/references/%(uploader)s-%(id)s.%(ext)s" "LIEN"
```

Les sous-titres automatiques sont souvent imparfaits. S'il n'y en a pas, télécharge l'audio et transcris-le avec la skill `whisper`.

### Quelques vidéos d'une liste

Les 5 premières d'une playlist :

```bash
yt-dlp --no-overwrites --restrict-filenames --playlist-items 1-5 -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/bv*+ba/b" --merge-output-format mp4 -o "video/references/%(uploader)s-%(id)s.%(ext)s" "LIEN"
```

## Et ensuite

- **Analyser une vidéo de référence** (accroche, plans, textes, rythme) : skill `reverse-any-video`. Pour un Reel ou un TikTok public, le connecteur ViralDecoder peut l'analyser directement depuis le lien, sans téléchargement.
- **Récupérer le texte** : skill `whisper`.
- **Recadrer, couper, compresser** : skill `ffmpeg`.

## Erreurs fréquentes

| Message | Cause et solution |
|---|---|
| `Sign in to confirm you're not a bot` | YouTube bloque l'adresse : mets yt-dlp à jour et réessaie plus tard. N'utilise pas de cookies sans l'accord de l'utilisateur. |
| `HTTP Error 403: Forbidden` | Version trop ancienne : mets yt-dlp à jour. |
| `login required` / `This content isn't available` (Instagram, Facebook) | Contenu privé ou réservé aux connectés : dis-le à l'utilisateur, ne contourne pas. |
| `ffmpeg not found` / `ffprobe and ffmpeg not found` | Installe FFmpeg (skill `ffmpeg`). |
| `Requested format is not available` | Lance `yt-dlp -F "LIEN"` pour voir les formats, ou retire l'option `-f`. |

## Limites de la session cloud

Dans une session Claude Code dans le cloud, le réseau bloque en général YouTube, Instagram, TikTok et Facebook. yt-dlp s'y installe mais ne peut rien télécharger : fais-le dans une session Claude Desktop sur l'ordinateur de l'utilisateur.
