# MP3Tube

Prosty skrypt Python do pobierania dźwięku z filmów YouTube i konwertowania do formatu MP3.

## Wymagania

- Python 3.7+
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [FFmpeg](https://ffmpeg.org/download.html)

## Instalacja

1. Sklonuj repozytorium:
```bash
git clone https://github.com/TWOJ_USERNAME/MP3Tube.git
cd MP3Tube
```

2. Zainstaluj zależności Python:
```bash
pip install -r requirements.txt
```

3. Zainstaluj FFmpeg:
   - **Windows**: Pobierz z [ffmpeg.org](https://ffmpeg.org/download.html) i dodaj do PATH
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt install ffmpeg`

## Użycie

### Interaktywnie:
```bash
python mp3tube.py
```

### Z argumentem URL:
```bash
python mp3tube.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Z własnym folderem docelowym:
```bash
python mp3tube.py "https://www.youtube.com/watch?v=VIDEO_ID" "./moja_muzyka"
```

## Licencja

MIT
