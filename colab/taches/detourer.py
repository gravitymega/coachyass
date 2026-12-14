"""Travail « detourer » : enlève le fond des photos (BiRefNet via rembg, MIT).

Champs : entree (image ou liste), modele (birefnet-general par défaut ; « birefnet-portrait » pour une personne).
Sortie : <nom>.png transparent.
"""
from rembg import new_session, remove

from commun import entrees, lire_travail

t, sortie = lire_travail()
session = new_session(t.get('modele', 'birefnet-general'))
for f in entrees(t):
    out = sortie / f'{f.stem}.png'
    out.write_bytes(remove(f.read_bytes(), session=session))
    print(f'{f} → {out.name}')
