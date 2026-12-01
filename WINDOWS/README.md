# Playlist Manager

> 🇫🇷 [Version française disponible ici](README_FR.md)

A Windows GUI application to download and manage music playlists, with a built-in Wi-Fi server for mobile sync.

## Download

Latest version: **v2.0.0**  
**[⬇ Download PlaylistManager.exe](https://github.com/Yma061/playlist-mp3-downloader/releases/download/v2.0.0/PlaylistManager.exe)**

> Windows only — no installation required, just double-click to launch.

### ⚠️ Windows warning on first launch

Windows may display a security warning because the file is not signed by a certified publisher. This is normal for an independent application.

**To launch the application:**

1. Click **"More info"**
2. Click **"Run anyway"**

On first launch, a UAC prompt will appear to allow port 8888 through the firewall — click **Yes** once and it will never appear again.

---

## Features

### 🔗 Add a playlist from a link
Paste a public playlist link: the service is detected automatically.

| Service | MP3 files | YouTube playlist | Developer account |
|---|---|---|---|
| Spotify | Yes | Yes | No |
| Deezer | Yes | Yes | No |
| Apple Music | Yes | Yes | No |
| SoundCloud | Yes | Yes | No |
| YouTube | Yes | — | No |

- For Spotify, Deezer and Apple Music, each track is searched on YouTube Music and the right version is picked (title, artist, duration; live, karaoke and cover versions are rejected).
- 192 kbps MP3 with title, artist and album tags, saved to `~/PlaylistManager/<playlist>/`.
- YouTube playlist: Google sign-in in the browser on the first import, automatic resume if the daily API quota is reached.

### 📊 From an Excel file
Drop an `.xlsx` file: pick the sheet, the column and the first row, then download as MP3 in file order.

### 🎧 Library and player
All downloaded playlists, with a built-in player (play, next, previous, volume) and playlist deletion.

### 📱 Phone sync (built-in Wi-Fi server)
- The Android app finds the computer automatically on the same Wi-Fi.
- The Sync screen shows the computer's address and a QR code that opens the web player on the phone.
- Desktop commands (downloads, opening folders) are only accepted from the computer itself.

---

## Interface

- Playlist Manager visual identity (Inter font, rose and silver)
- Track-by-track progress: in progress, downloaded, not found, with estimated time left
- "Retry missing tracks" button and `non_trouves.txt` file
- Dark / light theme, FR / EN language
- Recent activity history, sound when a task completes

Requires Edge's **WebView2** engine, already installed on up-to-date Windows 10 and 11.

---

## Installation from source

```bash
pip install -r requirements.txt
python app.py
```

### Build .exe

```bash
pyinstaller PlaylistManager.spec
```

---

## Technologies

Python · pywebview (WebView2) · HTML/CSS · yt-dlp · FastAPI · uvicorn · ytmusicapi · Deezer API · Spotify · SoundCloud · Apple Music · YouTube Data API v3 · openpyxl · keyring · PyInstaller

---

## License

[MIT](LICENSE) © 2026 Yma061
