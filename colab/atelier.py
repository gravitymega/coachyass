#!/usr/bin/env python3
"""Atelier Colab : fait les travaux déposés par Claude dans colab/travaux/*.json.

Lancé par le notebook colab/atelier-claude.ipynb (carte graphique gratuite de Colab).
Chaque travail est un fichier JSON :
    {"id": "…", "type": "voix|transcrire|nettoyer-son|detourer|essai", "etat": "a-faire", "entree": "chemin/dans/le/depot", …}
Les résultats vont dans colab/resultats/<id>/ et le fichier passe à "fait" ou "erreur".
Le notebook n'importe jamais torch : chaque tâche tourne dans un sous-processus, donc
une installation qui change la version de torch (Chatterbox) ne demande pas de redémarrage.
"""
import json
import subprocess
import sys
import time
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
TRAVAUX = RACINE / 'colab' / 'travaux'
RESULTATS = RACINE / 'colab' / 'resultats'
TACHES = RACINE / 'colab' / 'taches'

# Paquets à installer par type de travail (une fois par session Colab).
PAQUETS = {
    'voix': ['chatterbox-tts>=0.1.7'],
    'transcrire': ['faster-whisper>=1.1'],
    'nettoyer-son': ['demucs>=4.0.1'],
    'detourer': ['rembg>=2.0.60', 'onnxruntime'],
    'essai': [],
}
SCRIPTS = {
    'voix': 'voix.py',
    'transcrire': 'transcrire.py',
    'nettoyer-son': 'nettoyer_son.py',
    'detourer': 'detourer.py',
    'essai': 'essai.py',
}
_installes = set()


def installer(type_):
    if type_ in _installes or not PAQUETS[type_]:
        _installes.add(type_)
        return
    print(f'  installation : {" ".join(PAQUETS[type_])}')
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', *PAQUETS[type_]], check=True)
    _installes.add(type_)


def lister():
    travaux = []
    for f in sorted(TRAVAUX.glob('*.json')):
        try:
            t = json.loads(f.read_text(encoding='utf-8'))
        except json.JSONDecodeError as e:
            print(f'⚠️ {f.name} illisible : {e}')
            continue
        if t.get('etat', 'a-faire') == 'a-faire':
            travaux.append((f, t))
    return travaux


def faire(fichier, t):
    tid = t.get('id') or fichier.stem
    type_ = t.get('type')
    sortie = RESULTATS / tid
    sortie.mkdir(parents=True, exist_ok=True)
    debut = time.time()
    if type_ not in SCRIPTS:
        return 'erreur', f'type inconnu : {type_!r} (permis : {", ".join(SCRIPTS)})'
    try:
        installer(type_)
        r = subprocess.run([sys.executable, str(TACHES / SCRIPTS[type_]), str(fichier), str(sortie)],
                           cwd=RACINE, capture_output=True, text=True)
    except subprocess.CalledProcessError as e:
        return 'erreur', f'installation impossible : {e}'
    journal = (r.stdout + ('\n--- erreurs ---\n' + r.stderr if r.stderr.strip() else '')).strip()
    (sortie / 'journal.txt').write_text(journal + '\n', encoding='utf-8')
    duree = f'{time.time() - debut:.0f} s'
    if r.returncode:
        return 'erreur', f'code {r.returncode} après {duree} : ' + r.stderr.strip()[-600:]
    return 'fait', duree


def main():
    travaux = lister()
    if not travaux:
        print('Aucun travail en attente. Rien à faire 🙂')
        return 0
    print(f'{len(travaux)} travail(aux) en attente.')
    for fichier, t in travaux:
        print(f'\n▶ {fichier.name} ({t.get("type")})')
        etat, detail = faire(fichier, t)
        t['etat'] = etat
        t['resultat'] = detail
        t['termine_le'] = time.strftime('%Y-%m-%d %H:%M:%S')
        fichier.write_text(json.dumps(t, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(('  ✅ ' if etat == 'fait' else '  ❌ ') + detail)
    return 0


if __name__ == '__main__':
    sys.exit(main())
