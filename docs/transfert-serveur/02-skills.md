# Skills (compétences) utilisées

Une skill est un mode d'emploi que Claude charge pour un type de tâche. Sur le serveur, les skills disponibles dépendent des plugins installés (`/plugin`) ; celles-ci étaient disponibles dans la session cloud du 6 décembre 2026.

## Les plus utiles pour Gravity / OSMM

| Skill | Sert à |
|---|---|
| `anthropic-skills:pdf` | Créer/lire des PDF (calendriers, factures, affiches, kit d'impression) |
| `anthropic-skills:docx` | Documents Word (ententes, fiches joueurs) |
| `anthropic-skills:xlsx` | Feuilles Excel (listes de joueurs, budgets) |
| `anthropic-skills:pptx` | Présentations |
| `anthropic-skills:google-workspace` | Gmail, Agenda, Drive, Docs, Sheets |
| `anthropic-skills:web-artifacts-builder` | Pages web interactives |
| `anthropic-skills:deep-research` | Recherche approfondie (gymnases, organismes, subventions) |
| `anthropic-skills:skill-creator` | Créer une nouvelle skill sur mesure |
| `postiz:postiz` | Planifier des publications sur les réseaux sociaux |
| `dataviz`, `data:*` | Graphiques, tableaux de bord, analyse de données (stats Instagram, matchs) |
| `design:*` | Critique de design, accessibilité, textes d'interface |
| `supabase:supabase` | Tout ce qui touche Supabase (tables, RLS, fonctions) |
| `engineering:code-review`, `code-review`, `simplify`, `security-review` | Revue du code avant fusion |
| `engineering:deploy-checklist` | Vérification avant mise en ligne |
| `productivity:memory-management`, `productivity:task-management` | Mémoire et listes de tâches |
| `run` | Lancer un site/app pour vérifier un changement |
| `loop` | Répéter une tâche à intervalle (ex. vérifier un déploiement) |

## Autres skills disponibles

- `brightdata-plugin:*` : scraping et recherche web (payant chez Bright Data : **ne pas utiliser** sans accord, règle aucun frais).
- `finance:*`, `numbers-game:*`, `sales:*` : comptabilité, ventes, CRM (pas utilisées pour Gravity).
- `desktop-commander:*` : terminal et fichiers sur un ordinateur local (utile sur le serveur lui-même).
- `session-start-hook`, `update-config`, `fewer-permission-prompts`, `keybindings-help` : réglages de Claude Code.

## Commandes pratiques dans `claude`

- `/mcp` : connecter / authentifier les connecteurs.
- `/plugin` : installer des plugins (qui apportent des skills).
- `/init` : régénérer un `CLAUDE.md` (inutile ici, il existe déjà).
