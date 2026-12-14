"""Travail « nettoyer-son » : sépare la voix du reste (Demucs htdemucs, MIT).

Champs : entree (vidéo ou son, ou liste). Sorties : <nom>-voix.mp3 et <nom>-fond.mp3
(gymnase, ballons, musique). Pour remettre la voix propre sur la vidéo, c'est Claude qui le fait ensuite.
"""
import subprocess
import sys
from pathlib import Path

from commun import appareil, en_mp3, entrees, ffmpeg, lire_travail

t, sortie = lire_travail()
dev = appareil()
for f in entrees(t):
    wav = sortie / f'{f.stem}-source.wav'
    ffmpeg('-i', f, '-vn', '-ac', '2', '-ar', '44100', wav)
    print(f'Séparation de {f} sur {dev}…')
    subprocess.run([sys.executable, '-m', 'demucs', '--two-stems=vocals', '-n', 'htdemucs', '-d', dev,
                    '-o', str(sortie / 'demucs'), str(wav)], check=True)
    d = sortie / 'demucs' / 'htdemucs' / wav.stem
    for src, nom in (('vocals.wav', 'voix'), ('no_vocals.wav', 'fond')):
        cible = sortie / f'{f.stem}-{nom}.wav'
        Path(d / src).rename(cible)
        en_mp3(cible)
        cible.unlink()
    wav.unlink()
    subprocess.run(['rm', '-rf', str(sortie / 'demucs')])
    print(f'  → {f.stem}-voix.mp3 et {f.stem}-fond.mp3')
