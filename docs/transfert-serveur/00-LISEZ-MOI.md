# Transfert vers le serveur : tout ce que Claude faisait pour Yassine

Préparé le 6 décembre 2026 par Claude Code (session cloud), à lire en premier par la session Claude du serveur (ex. **harley-lab**) ou par un nouveau compte.

## Ordre de lecture

| Fichier | Contenu |
|---|---|
| `00-LISEZ-MOI.md` | Ce fichier : démarrage rapide |
| `01-taches.md` | Les tâches faites pour Yassine (août → 6 déc. 2026) et les **points encore ouverts** |
| `02-skills.md` | Les skills (compétences) utilisées et quand s'en servir |
| `03-connecteurs.md` | Les connecteurs (Gmail, Notion, Netlify, Canva…) : lesquels marchent, ce qu'ils contrôlent |
| `04-outils-et-acces.md` | Les outils de travail : hébergements, comptes, variables secrètes (**noms seulement**), dépôt GitHub, règles de travail |
| `CLAUDE.md` | Les instructions du projet (copie de la racine du dépôt) |
| `contexte/` | La mémoire détaillée par sujet (copie de `docs/contexte/`), dont `historique-discussions.md` |
| `scripts/instagram-heures.mjs` | Script d'analyse des heures de publication Instagram |

## Démarrage rapide sur le serveur

1. Cloner ou mettre à jour le dépôt : `git clone https://github.com/gravitymega/coachyass` (ou `git pull` s'il existe déjà). Le dépôt contient déjà `CLAUDE.md` et `docs/contexte/` : ce zip en est une photo du 6 décembre 2026, plus les fichiers 00 à 04.
2. Lancer `claude` dans le dossier du dépôt : `CLAUDE.md` est lu automatiquement.
3. Connecter les connecteurs avec `/mcp` (voir `03-connecteurs.md`). Chaque connexion se fait par le navigateur, **jamais en collant un mot de passe ou une clé dans le chat**.
4. Relire les « Points encore ouverts » dans `01-taches.md`.

## Règles qui ne changent pas

- Paiement : **virement Interac seulement** (Zeffy retiré le 25 nov. 2026).
- **Aucun frais** hors abonnement Claude : plans gratuits seulement. Pas de `ANTHROPIC_API_KEY` sans accord explicite.
- **Aucun secret** dans le code ni dans le chat : variables d'environnement Netlify / secrets Cloudflare.
- Le **documentaire** (`documentaire/`, `voix-locale/`) ne va sur aucun site.
- Courriels envoyés pour Yassine : toujours `mqtad9@hotmail.com` en copie.
- Talent Perlé (Karim) et le jeu Hbibiti (Ali et Asma) restent **hors** Gravity/OSMM.
- Travail par branche + Pull Request ; fusion dans `main` = mise en ligne. Ne pas fusionner sans la demande de Yassine.

## Comptes

Le nouveau compte Gmail créé par Yassine contrôle aussi le serveur. Son adresse et ce qu'il contrôle restent à préciser par Yassine. À noter ensuite dans `04-outils-et-acces.md` et dans `CLAUDE.md`.
