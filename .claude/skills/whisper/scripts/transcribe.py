#!/usr/bin/env python3
"""Transcrit un fichier audio ou vidéo avec faster-whisper et écrit un .srt, .vtt, .txt ou .json.

Exemple :
    python transcribe.py video/reel.mp4 --language it --model small --format srt

Installation : pip install -U faster-whisper  (FFmpeg n'est pas nécessaire pour ce script).
Le premier lancement télécharge le modèle depuis huggingface.co.
"""

import argparse
import json
import sys
from pathlib import Path


def timestamp(seconds: float, sep: str) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}{sep}{ms:03d}"


def write_output(segments, path: Path, fmt: str) -> None:
    if fmt == "srt":
        blocks = [
            f"{i}\n{timestamp(seg['start'], ',')} --> {timestamp(seg['end'], ',')}\n{seg['text']}\n"
            for i, seg in enumerate(segments, 1)
        ]
        path.write_text("\n".join(blocks), encoding="utf-8")
    elif fmt == "vtt":
        blocks = [
            f"{timestamp(seg['start'], '.')} --> {timestamp(seg['end'], '.')}\n{seg['text']}\n"
            for seg in segments
        ]
        path.write_text("WEBVTT\n\n" + "\n".join(blocks), encoding="utf-8")
    elif fmt == "txt":
        path.write_text("\n".join(seg["text"] for seg in segments) + "\n", encoding="utf-8")
    else:
        path.write_text(json.dumps(segments, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Transcription avec faster-whisper")
    parser.add_argument("input", help="fichier audio ou vidéo")
    parser.add_argument("--language", required=True, help="code langue : it, fr, en...")
    parser.add_argument("--model", default="small", help="tiny, base, small, medium, large-v3 (défaut : small)")
    parser.add_argument("--format", default="srt", choices=["srt", "vtt", "txt", "json"])
    parser.add_argument("--prompt", default=None, help="noms propres à bien écrire, ex. 'AutomaIA, Rimini'")
    parser.add_argument("--translate", action="store_true", help="traduire en anglais au lieu de transcrire")
    parser.add_argument("--output", default=None, help="fichier de sortie (défaut : même nom, autre extension)")
    args = parser.parse_args()

    src = Path(args.input)
    if not src.is_file():
        print(f"Fichier introuvable : {src}", file=sys.stderr)
        return 1
    out = Path(args.output) if args.output else src.with_suffix(f".{args.format}")
    if out.exists():
        print(f"{out} existe déjà : choisis un autre nom avec --output.", file=sys.stderr)
        return 1

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("faster-whisper manque : pip install -U faster-whisper", file=sys.stderr)
        return 1

    model = WhisperModel(args.model, device="auto", compute_type="default")
    seg_iter, info = model.transcribe(
        str(src),
        language=args.language,
        task="translate" if args.translate else "transcribe",
        initial_prompt=args.prompt,
        vad_filter=True,  # ignore les silences, là où Whisper invente des phrases
        condition_on_previous_text=False,  # évite les répétitions en boucle
    )
    segments = [
        {"start": round(s.start, 3), "end": round(s.end, 3), "text": s.text.strip()}
        for s in seg_iter
        if s.text.strip()
    ]
    write_output(segments, out, args.format)
    print(f"{len(segments)} segments, {info.duration:.1f} s d'audio, langue {info.language} -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
