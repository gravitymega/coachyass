"""Petits outils partagés par les tâches de l'atelier Colab."""
import json
import shutil
import subprocess
import sys
from pathlib import Path


def lire_travail():
    if len(sys.argv) != 3:
        sys.exit('usage : tache.py travail.json dossier-de-sortie')
    t = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    sortie = Path(sys.argv[2])
    sortie.mkdir(parents=True, exist_ok=True)
    return t, sortie


def entrees(t):
    """« entree » peut être un chemin ou une liste de chemins (relatifs à la racine du dépôt)."""
    e = t.get('entree') or t.get('entrees')
    if not e:
        sys.exit('Le travail n\'a pas d\'« entree ».')
    liste = [e] if isinstance(e, str) else list(e)
    chemins = [Path(x) for x in liste]
    manquants = [str(c) for c in chemins if not c.exists()]
    if manquants:
        sys.exit('Fichier(s) introuvable(s) dans le dépôt : ' + ', '.join(manquants))
    return chemins


def ffmpeg(*args):
    if not shutil.which('ffmpeg'):
        sys.exit('ffmpeg absent')
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', *map(str, args)], capture_output=True, text=True)
    if r.returncode:
        sys.exit('ffmpeg : ' + r.stderr[-500:])


def en_mp3(wav, debit='192k'):
    mp3 = Path(wav).with_suffix('.mp3')
    ffmpeg('-i', wav, '-b:a', debit, mp3)
    return mp3


def appareil():
    import torch
    return 'cuda' if torch.cuda.is_available() else 'cpu'
