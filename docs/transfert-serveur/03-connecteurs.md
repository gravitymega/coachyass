# Connecteurs (MCP)

État observé dans la session cloud du 6 décembre 2026. Sur le serveur, chaque connecteur se connecte avec `/mcp` (ou dans claude.ai → Paramètres → Connecteurs) : l'authentification se fait dans le navigateur, **jamais en collant un mot de passe ou une clé dans le chat**. Les connecteurs claude.ai suivent le compte claude.ai : avec un **autre compte** (ex. le nouveau Gmail), il faut les reconnecter.

## Connectés et utiles

| Connecteur | Contrôle | Usage pour Yassine |
|---|---|---|
| **GitHub** (`gh` / GitHub MCP) | Dépôt `gravitymega/coachyass` : branches, PR, fusion | Tout le code des sites ; fusion = mise en ligne |
| **Netlify** | Sites, déploiements, variables d'environnement | Coaching, Gravity, OSMM, Dashboard, mailer, Talent Perlé |
| **Cloudflare Developer Platform** | Workers, KV, D1, R2 | Art craft (`coachyass`), jeu `jeu-hbibiti`, KV `art-craft-chaine` (serveur MCP marqué obsolète : préférer https://mcp.cloudflare.com/mcp) |
| **Gmail** | Lire, chercher, brouillons, envoyer | Courriels (toujours cc `mqtad9@hotmail.com`) |
| **Google Calendar** | Événements | Matchs, entraînements, réservations de gymnase |
| **Google Drive / Docs / Sheets / Slides** | Fichiers Google | Feuille Gravity Prep, documents d'équipe |
| **Notion** | Pages, bases | Réservations, base « Inscription GRAV » |
| **Canva** | Designs, exports | Affiches, stories, visuels |
| **Adobe for creativity** (Express) | Designs, images, vidéos, PDF | Affiches, retouches, PDF |
| **Descript**, **Clipkit**, **HyperFrames (HeyGen)** | Montage vidéo, sous-titres, clips | Reels, vidéos Playbook |
| **Bitly** | Liens courts, codes QR | Codes QR des affiches |
| **Windsor.ai**, **Supermetrics** | Statistiques marketing (Instagram, Facebook, YouTube…) | Vues/portée Instagram une fois les comptes reliés |
| **Firecrawl** | Recherche et lecture de pages web | Recherches (gymnases, clubs) |
| **Claude Docs**, **claude-artifacts** | Documents et pages partageables claude.ai | Rapports, pages à partager |
| **claude-code-remote** | Sessions cloud, tâches planifiées, environnements, Remote Control | Relier le serveur (harley-lab), rappels |
| **Wispr Flow** | Notes de réunion, agenda | Réunions |
| **Spotify**, **PocketSmith**, **Bigdata.com** | Musique, finances perso, données financières | Peu utilisés |

## À connecter / en panne le 6 déc. 2026

- **Higgsfield** (vidéo IA) : échec de connexion, à réessayer.
- **Roboflow** (vision par ordinateur, Art craft) et **alphaXiv** : demandent une authentification.
- Plugins **Datadog**, **BigQuery** : authentification requise (pas utiles pour Gravity).
- Plugins Asana, Atlassian, Figma, Linear, Slack, HubSpot, Salesforce, ClickUp, Amplitude, etc. : bloqués par le réseau de la session cloud (pas utilisés).

## Instagram / Meta (pas un connecteur MCP)

L'API Meta passe par la fonction Netlify `gravity-admin-dashboard/netlify/functions/instagram.js` avec le secret `META_PAGE_ACCESS_TOKEN` (compte @gravitybasketball_mtl). Étapes dans `contexte/meta-instagram.md`. @gravityplaybook n'est pas encore relié.
