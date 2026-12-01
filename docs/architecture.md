# Architecture

Le projet suit CRISP-DM et adopte une architecture hybride modulaire progressive orientée pipeline ML. Chaque composant est créé lorsque son utilisation devient nécessaire.

| Emplacement | Responsabilité |
| --- | --- |
| `data/raw/` | Conserver les données originales en l’état. |
| `notebooks/` | Accueillir l’exploration et ses observations. |
| `docs/` | Documenter le contexte métier et l’architecture. |
| `src/` | Accueillir le code Python réutilisable. |
| `.venv/` | Isoler l’interpréteur, les dépendances et le noyau Jupyter. |
| `.vscode/` | Définir l’interpréteur par défaut du projet. |

Le fichier `requirements.txt` fixe les versions des dépendances directes. Le fichier `.gitignore` protège notamment les environnements locaux, les données et les sorties générées contre un ajout accidentel au dépôt.

Les traitements réutilisables seront extraits dans `src/` au fil des besoins. Un dossier `pipelines/` sera créé lorsqu’un enchaînement de traitements devra être exécuté de façon répétable. Les données dérivées auront un emplacement distinct des sources dès leur première production. Les tests, configurations, artefacts et rapports seront ajoutés avec les composants qui les nécessitent. L’API et le suivi seront structurés lorsque le contrat d’intégration à SentimentAI sera défini.
