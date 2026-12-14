"""Travail « voix » : clone une voix (Chatterbox) en réutilisant voix-locale/clone.py.

Champs : entree (échantillon), texte (texte ou chemin .txt), consentement (true obligatoire),
langue, expressivite, fidelite, graine (ou graines : liste → plusieurs prises), nom.
"""
import subprocess
import sys

from commun import entrees, lire_travail

t, sortie = lire_travail()
if t.get('consentement') is not True:
    sys.exit('Refusé : « consentement »: true est obligatoire (voix de l’utilisateur ou personne d’accord).')
ech = entrees(t)[0]
texte = t.get('texte')
if not texte:
    sys.exit('Champ « texte » manquant.')
graines = t.get('graines') or [t.get('graine', 7)]
nom = t.get('nom', 'voix-off')
for g in graines:
    cmd = [sys.executable, 'voix-locale/clone.py', '--echantillon', str(ech), '--texte', str(texte),
           '--sortie', str(sortie / f'{nom}-graine{g}.wav'), '--langue', t.get('langue', 'fr'),
           '--expressivite', str(t.get('expressivite', 0.5)), '--fidelite', str(t.get('fidelite', 0.5)),
           '--graine', str(g), '--consentement']
    print('$', ' '.join(cmd))
    subprocess.run(cmd, check=True)
