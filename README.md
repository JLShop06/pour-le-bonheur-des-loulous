# Pour le Bonheur des Loulous

Site vitrine de l'association de protection animale Pour le Bonheur des Loulous, Drap (06340), Alpes-Maritimes.

- Les pages du site sont à la racine et dans `loulous/` (une fiche par animal).
- `source/` contient de quoi régénérer le site : `data.py` (fiches des animaux et questions fréquentes) et `build.py` (pages). Copier `img/` et `fonts/` à côté, puis lancer `python3 build.py`.
- Version de démonstration : les pages portent `noindex`. Passer `DEMO` à `False` dans `build.py` pour la mise en ligne officielle.
