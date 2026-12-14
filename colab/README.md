# Atelier Colab : les gros calculs de Claude sur la carte graphique gratuite de Google

Claude n'a pas accès à Colab (ni à ton compte Google). On passe donc par le dépôt GitHub, qui sert de boîte aux lettres :

1. Claude dépose un travail dans `colab/travaux/<id>.json` sur la branche **`colab-travaux`**.
2. Tu ouvres `atelier-claude.ipynb` dans Colab (compte **moqtad6@gmail.com**) → Exécution → **Tout exécuter**.
3. Le notebook fait les travaux sur la carte graphique T4, met les fichiers dans `colab/resultats/<id>/` et les renvoie dans le dépôt.
4. Tu dis « Colab fini » à Claude, qui reprend les résultats (montage, sous-titres incrustés, publication…).

Gratuit : Colab gratuit seulement (quelques heures de carte graphique par jour). Aucun secret dans le code : le jeton GitHub est dans les **Secrets Colab** (`GITHUB_TOKEN`), voir le notebook.

## Mise en route (une fois)

- Colab → Fichier → Ouvrir le notebook → onglet **GitHub** → coche « Inclure les dépôts privés » → `gravitymega/coachyass`, branche `colab-travaux`, fichier `colab/atelier-claude.ipynb`. Ou Fichier → Importer le notebook avec le fichier `.ipynb`. Colab garde une copie dans le Drive (« Colab Notebooks »).
- Exécution → Modifier le type d'exécution → **T4 GPU**.
- Jeton GitHub (fine-grained, dépôt `gravitymega/coachyass` seulement, **Contents : Read and write**) → clé 🔑 de Colab → secret `GITHUB_TOKEN`.

## Travaux possibles

| type | Outil (licence) | Champs | Résultat |
|---|---|---|---|
| `essai` | — | `message` | `essai.txt` (carte graphique, ffmpeg) |
| `voix` | Chatterbox (MIT), via `voix-locale/clone.py` | `entree` (échantillon), `texte`, **`consentement: true`**, `langue`, `expressivite`, `fidelite`, `graine` ou `graines` (plusieurs prises), `nom` | `<nom>-graineN.wav` + `.mp3` |
| `transcrire` | Whisper large-v3, faster-whisper (MIT) | `entree` (une ou plusieurs vidéos / sons), `langue` (`fr`, `en`, `auto`), `mots_par_ligne` (ex. 4 pour des Reels) | `.srt`, `.txt`, `.json` |
| `nettoyer-son` | Demucs htdemucs (MIT) | `entree` | `<nom>-voix.mp3`, `<nom>-fond.mp3` |
| `detourer` | BiRefNet via rembg (MIT) | `entree` (images), `modele` (`birefnet-general`, `birefnet-portrait`) | `.png` transparent |

`entree` = chemin dans le dépôt (ou liste). Un travail passe de `a-faire` à `fait` ou `erreur` (`resultat` dit pourquoi ; le journal complet est dans `colab/resultats/<id>/journal.txt`). Pour refaire un travail, remettre `"etat": "a-faire"`.

Exemple :
```json
{ "id": "2026-12-14-sous-titres-piscine", "type": "transcrire", "etat": "a-faire",
  "entree": ["documentaire/rushes/piscine-01.mp4"], "langue": "fr", "mots_par_ligne": 4 }
```

## Ajouter un type de travail

Un script `colab/taches/<nom>.py` qui lit `sys.argv[1]` (le JSON) et écrit dans `sys.argv[2]` (`commun.lire_travail()`), plus une ligne dans `PAQUETS` et `SCRIPTS` de `atelier.py`. Le notebook n'importe jamais torch : chaque tâche tourne dans un sous-processus, donc pas de redémarrage après une installation.
