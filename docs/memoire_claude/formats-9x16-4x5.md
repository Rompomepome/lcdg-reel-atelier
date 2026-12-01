---
name: formats-9x16-4x5
description: "Plus de format LinkedIn (carré 1:1) : reels LCDG et Medadom livrés en 9:16 et 4:5 seulement (01/12/2026)"
metadata:
  type: feedback
  modified: 2026-12-01
---

Romain, 01/12/2026 : « ne fais plus de format LinkedIn, tu fais uniquement en format réel et 4:5, idem pour les
réels LCDG, enregistre cette demande ».

**How to apply :** pour tout reel (LCDG et Medadom Professionnel), livrer le 9:16 et le 4:5 ; couvertures 9:16
et 4:5 ; versions pub dans les deux mêmes formats ; légendes Instagram, Facebook et publicité Meta, sans légende
LinkedIn.
- LCDG : rendre le 9:16 seul (`render.py`, pas `render_carre.py` ni `livrer.py`), puis en tirer le 4:5 par
  recadrage centré (`crop=1080:1350:0:285`) : le gabarit LCDG tient tout dans cette zone sûre.
- Medadom Professionnel : `fabrique.py` rend le 9:16 puis un **4:5 natif** (`--format 4x5`, ajouté le 01/12/2026).
  Pas de recadrage : sur les reels dysthyroïdie et PrEP, il coupait le logo Medadom, la barre de progression et le
  bas des dessins (l'entête du gabarit Medadom est au-dessus de y 285).

Les carrousels Medadom gardent leur PDF LinkedIn tant que Romain ne dit pas le contraire (demande du 23/11 :
« juste le pdf en 1:1 pour LinkedIn et le carrousel en 4:5 »).
