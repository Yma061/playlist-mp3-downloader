# Playlist Manager

Application Windows avec interface graphique pour télécharger et gérer des playlists musicales, avec un serveur Wi-Fi intégré pour synchroniser avec le mobile.

## Téléchargement

Dernière version : **v2.0.0**  
**[⬇ Télécharger PlaylistManager.exe](https://github.com/Yma061/playlist-mp3-downloader/releases/download/v2.0.0/PlaylistManager.exe)**

> Windows uniquement — aucune installation requise, double-cliquez pour lancer.

### ⚠️ Avertissement Windows au premier lancement

Windows peut afficher un message de sécurité car le fichier n'est pas signé par un éditeur certifié. C'est normal pour une application indépendante.

**Pour lancer l'application :**

1. Clique sur **"Informations complémentaires"**
2. Clique sur **"Exécuter quand même"**

Au premier lancement, une invite UAC apparaît pour autoriser le port 8888 dans le pare-feu — clique **Oui** une seule fois, c'est permanent.

---

## Fonctionnalités

### 🔗 Ajouter une playlist depuis un lien
Colle le lien d'une playlist publique : le service est reconnu automatiquement.

| Service | Fichiers MP3 | Playlist YouTube | Compte développeur |
|---|---|---|---|
| Spotify | Oui | Oui | Non |
| Deezer | Oui | Oui | Non |
| Apple Music | Oui | Oui | Non |
| SoundCloud | Oui | Oui | Non |
| YouTube | Oui | — | Non |

- Pour Spotify, Deezer et Apple Music, chaque titre est recherché sur YouTube Music et la bonne version est choisie (titre, artiste, durée ; les versions live, karaoké ou reprises sont écartées).
- MP3 en 192 kbps avec titre, artiste et album dans les tags, rangés dans `~/PlaylistManager/<playlist>/`.
- Playlist YouTube : connexion Google dans le navigateur au premier import, reprise automatique si la limite quotidienne de l'API est atteinte.

### 📊 Depuis un fichier Excel
Glisse un fichier `.xlsx` : choix de la feuille, de la colonne et de la première ligne, puis téléchargement en MP3 dans l'ordre du fichier.

### 🎧 Bibliothèque et lecteur
Toutes les playlists téléchargées, avec un lecteur intégré (lecture, suivant, précédent, volume) et la suppression d'une playlist.

### 📱 Synchro téléphone (serveur Wi-Fi intégré)
- L'app Android détecte l'ordinateur automatiquement sur le même Wi-Fi.
- L'écran Synchro affiche l'adresse de l'ordinateur et un QR code qui ouvre le lecteur web sur le téléphone.
- Les commandes de l'app de bureau (téléchargements, ouverture de dossiers) ne sont accessibles que depuis l'ordinateur lui-même.

---

## Interface

- Design de l'identité Playlist Manager (police Inter, rose et argent)
- Suivi titre par titre : en cours, téléchargé, introuvable, avec temps restant estimé
- Bouton « Réessayer les titres manquants » et fichier `non_trouves.txt`
- Thème sombre / clair, langue FR / EN
- Historique des dernières activités, son de fin de traitement

Nécessite le moteur **WebView2** d'Edge, déjà présent sur Windows 10 et 11 à jour.

---

## Installation depuis les sources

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
