# -*- mode: python ; coding: utf-8 -*-
# Construction du .exe :  pyinstaller Rosewax.spec  (résultat dans dist/Rosewax.exe)
import os
import shutil

from PyInstaller.utils.hooks import collect_all

# ffmpeg est intégré au .exe : chemin donné par FFMPEG_EXE, sinon celui trouvé dans le PATH.
FFMPEG = os.environ.get("FFMPEG_EXE") or shutil.which("ffmpeg")
if not FFMPEG:
    raise SystemExit("ffmpeg introuvable : installez-le ou définissez FFMPEG_EXE.")

datas = [('icon-192.png', '.'), ('icon-512.png', '.'), ('ui', 'ui')]
binaries = [(FFMPEG, '.')]
hiddenimports = [
    'openpyxl',
    'bs4',
    'segno',
    'mutagen',
    # Modules locaux
    'server',
    'jobs',
    'sources',
    'matching',
    'deezer',
    'deezer.api',
    'spotify',
    'spotify.api',
    'soundcloud',
    'soundcloud.api',
    'applemusic',
    'applemusic.api',
]

for package in ('yt_dlp', 'ytmusicapi', 'webview', 'uvicorn', 'fastapi', 'starlette', 'zeroconf'):
    pkg_datas, pkg_binaries, pkg_hidden = collect_all(package)
    datas += pkg_datas
    binaries += pkg_binaries
    hiddenimports += pkg_hidden


a = Analysis(
    ['app.py'],
    pathex=['.'],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['flask', 'numpy', 'PIL'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Rosewax',
    icon='icon.ico',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
