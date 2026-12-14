"""Travail « essai » : vérifie la carte graphique et l'outillage (aucun modèle)."""
import platform
import shutil
import subprocess

from commun import lire_travail

t, sortie = lire_travail()
gpu = subprocess.run(['nvidia-smi', '--query-gpu=name,memory.total', '--format=csv,noheader'],
                     capture_output=True, text=True).stdout.strip() if shutil.which('nvidia-smi') else ''
lignes = [
    f'Python : {platform.python_version()}',
    f'Carte graphique : {gpu or "aucune (Exécution → Modifier le type d’exécution → T4 GPU)"}',
    f'ffmpeg : {"oui" if shutil.which("ffmpeg") else "non"}',
    f'Message : {t.get("message", "")}',
]
(sortie / 'essai.txt').write_text('\n'.join(lignes) + '\n', encoding='utf-8')
print('\n'.join(lignes))
