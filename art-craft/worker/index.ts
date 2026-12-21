// Cloudflare Workers (parcours « Workers » du tableau de bord) : sert le site statique de dist/
// et la fonction serveur de l'IA (/api/coach), avec le même code que Netlify et Cloudflare Pages.
// (Radar terrain, Mode direct, Vidéo IA, Studio beat, Studio voix et Ma chaîne retirés le 20 déc. 2026.)
import { handleCoach } from '../netlify/functions/coach.mts';

type Env = {
  ASSETS: { fetch: (req: Request) => Promise<Response> };
  // Workers AI (IA gratuite de secours, voir netlify/lib/free-ai.ts).
  AI?: { run: (model: string, input: unknown) => Promise<unknown> };
} & Record<string, unknown>;

const getter = (env: Env) => (name: string) => (typeof env[name] === 'string' ? (env[name] as string) : undefined);

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const { pathname } = new URL(request.url);
    if (pathname === '/api/coach') return handleCoach(request, getter(env), env.AI);
    return env.ASSETS.fetch(request);
  },
};
