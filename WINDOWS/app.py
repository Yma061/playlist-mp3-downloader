"""
Playlist Manager — nouvelle interface de bureau.

Démarre le serveur local (server.py, port 8888) puis ouvre une fenêtre native
qui affiche l'interface HTML du dossier ui/ (moteur WebView2 d'Edge).
"""
import socket
import sys
import threading
import time

import webview

from server import PORT, start_in_background

URL = f"http://127.0.0.1:{PORT}/app/"


def _wait_for_server(timeout: float = 15.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", PORT), timeout=0.5):
                return True
        except OSError:
            time.sleep(0.1)
    return False


def main():
    threading.Thread(target=start_in_background, daemon=True).start()
    if not _wait_for_server():
        print(f"Le serveur local n'a pas démarré sur le port {PORT}.", file=sys.stderr)
        sys.exit(1)

    webview.create_window(
        "Playlist Manager",
        URL,
        width=1240,
        height=800,
        min_size=(980, 640),
        background_color="#17171C",
    )
    # private_mode=False : garde la langue et le thème choisis entre deux lancements.
    webview.start(private_mode=False)


if __name__ == "__main__":
    main()
