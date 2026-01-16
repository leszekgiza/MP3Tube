#!/usr/bin/env python3
"""
MP3Tube - YouTube to MP3 Converter
Pobiera dźwięk z filmów YouTube i konwertuje do MP3.
"""

import subprocess
import sys
import os


def check_dependencies():
    """Sprawdza czy yt-dlp i ffmpeg są zainstalowane."""
    missing = []

    try:
        subprocess.run(["yt-dlp", "--version"], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        missing.append("yt-dlp (instalacja: pip install yt-dlp)")

    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        missing.append("ffmpeg (pobierz z: https://ffmpeg.org/download.html)")

    if missing:
        print("Brakujące zależności:")
        for dep in missing:
            print(f"  - {dep}")
        return False

    return True


def download_audio(url: str, output_dir: str = "."):
    """Pobiera dźwięk z YouTube i konwertuje do MP3."""

    # Utwórz folder jeśli nie istnieje
    os.makedirs(output_dir, exist_ok=True)

    output_template = os.path.join(output_dir, "%(title)s.%(ext)s")

    cmd = [
        "yt-dlp",
        "-x",                       # Wyodrębnij tylko audio
        "--audio-format", "mp3",    # Konwertuj do MP3
        "--audio-quality", "0",     # Najlepsza jakość (0-9, 0=najlepsza)
        "-o", output_template,      # Szablon nazwy pliku
        "--no-playlist",            # Pobierz tylko jeden film, nie playlistę
        "--progress",               # Pokazuj postęp
        url
    ]

    print(f"\n🎵 Pobieranie: {url}")
    print("-" * 50)

    try:
        subprocess.run(cmd, check=True)
        print("-" * 50)
        print("✅ Gotowe! Plik MP3 został zapisany.")
    except subprocess.CalledProcessError as e:
        print(f"❌ Błąd podczas pobierania: {e}")
        sys.exit(1)


def main():
    print("=" * 50)
    print("   MP3Tube - YouTube to MP3 Converter")
    print("=" * 50)

    if not check_dependencies():
        sys.exit(1)

    # URL z argumentu lub z inputu
    if len(sys.argv) < 2:
        url = input("\n📎 Podaj URL filmu YouTube: ").strip()
    else:
        url = sys.argv[1]

    if not url:
        print("❌ Błąd: Nie podano URL")
        sys.exit(1)

    # Folder docelowy (opcjonalnie jako drugi argument)
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "."

    download_audio(url, output_dir)


if __name__ == "__main__":
    main()
