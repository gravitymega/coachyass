# Atelier Colab (14 décembre 2026)

Demandes : « Tu peux mettre Google Colab pour l'utiliser », « du compte Gmail moqtad6@gmail.com », « utilise le Colab pour les tâches que tu as l'habitude de faire ailleurs ».

- **Pourquoi** : l'environnement de Claude n'a pas de carte graphique, et Hugging Face y est bloqué (sauf dans l'environnement cloud personnel « coachyass »). Ça rendait lents ou impossibles le clonage de voix (Chatterbox : ~7 min pour 36 s), Whisper large et Demucs.
- **Comment** : Claude n'a pas accès à Colab, qui exige la connexion Google de l'utilisateur (compte **moqtad6@gmail.com**). Le dépôt sert donc de boîte aux lettres. Claude écrit `colab/travaux/<id>.json` sur la branche **`colab-travaux`**. L'utilisateur fait « Tout exécuter » dans `colab/atelier-claude.ipynb`, qui clone la branche, lance `colab/atelier.py` et pousse `colab/resultats/<id>/`. Claude fait ensuite `git fetch origin colab-travaux` et reprend les fichiers. Détails et format : `colab/README.md`.
- **Types** : `essai`, `voix` (réutilise `voix-locale/clone.py` ; `consentement: true` obligatoire), `transcrire` (faster-whisper large-v3, `.srt`/`.txt`/`.json`, `mots_par_ligne` pour les Reels), `nettoyer-son` (Demucs : voix / fond), `detourer` (BiRefNet via rembg). Toutes les licences sont MIT : le résultat peut être publié.
- **Écartés** (licence non commerciale) : XTTS-v2, MusicGen, SDXL-Turbo, NLLB.
- **Secret** : jeton GitHub fine-grained (dépôt coachyass seulement, Contents en lecture et écriture), rangé dans les Secrets Colab sous le nom `GITHUB_TOKEN`. Jamais dans le code ni dans le chat.
- Colab gratuit seulement (pas de Colab Pro). `/colab/*` renvoie une 404 sur le site Coaching (`_redirects`). Résultats du documentaire : privés, sur aucun site.
- Testé ici : l'orchestration (travail `essai`, type inconnu, refus sans consentement). **Pas testé sur Colab** (inaccessible depuis l'environnement de Claude) : à confirmer avec le travail `premier-essai`.
- Notebook autonome pour la voix seulement, sans GitHub : `voix-locale/cloner-ma-voix-colab.ipynb`.
