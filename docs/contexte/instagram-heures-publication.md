## Heures de publication Instagram (analyse du 6 décembre 2026)

**Règle à garder** : les reels importants **le soir entre 19 h et 21 h** (heure de Montréal), les **stories le matin** pour les annoncer. Éviter de lancer un reel important le matin ou en mi-journée (ex. « Switch », samedi 9 h).

### Résultats (41 publications, likes et commentaires selon l'heure)

Les vues exactes n'étaient pas disponibles : elles sont dans les statistiques Instagram, lisibles seulement quand le compte (@gravityplaybook) sera relié à l'API Meta (voir `meta-instagram.md`). L'analyse porte donc sur les likes et commentaires.

| Créneau | Likes moyens par publication |
|---|---|
| Soir 19 h – 22 h | **108** (≈ 41 sans le reel viral de 19 h 55 à 643 likes, soit le double du matin) |
| Matin 5 h – 11 h | ≈ 20 (10 h = pire heure, 9 likes en moyenne) |
| Mi-journée 11 h – 17 h | ≈ 19 |

- **21 h** est l'heure la plus régulière : 5 publications, 53 likes en moyenne.
- Les reels publiés le matin ou en mi-journée obtiennent environ **moitié moins** de réactions.
- Interprétation : l'audience (coachs et joueurs) est active après les entraînements et les matchs. Le créneau de série 19 h – 21 h est donc déjà le bon.

### Script pour refaire l'analyse

`scripts/instagram-heures.mjs` (Node 18+, aucune dépendance, bloqué en 404 sur le site Coaching par `_redirects`) :

- Depuis un fichier JSON exporté : `node scripts/instagram-heures.mjs publications.json`
- Directement depuis l'API, une fois le compte relié : `META_PAGE_ACCESS_TOKEN=… node scripts/instagram-heures.mjs --api --vues --sauver=pubs.json` (`--vues` ajoute vues et portée, permission `instagram_manage_insights`). Le jeton reste en variable d'environnement, jamais dans le code.
- Options : `--json`, `--fuseau=America/Montreal` (défaut).

Le script regroupe par créneau et par heure (heure locale), donne moyenne, médiane, commentaires, vues, et une colonne « sans exc. » qui retire les publications virales (plus de 5 fois la médiane). Meilleure / pire heure calculées seulement sur les heures avec au moins 3 publications.

**À refaire** quand @gravityplaybook est relié à l'API : relancer avec `--vues` pour confirmer la règle avec les vraies vues.
