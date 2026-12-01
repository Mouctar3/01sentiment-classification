# Classification des sentiments

Projet du programme SentimentAI, structuré selon CRISP-DM. L’objectif est de classer le sentiment des tweets du jeu de données Twitter US Airline Sentiment en trois classes : `positive`, `negative` et `neutral`. Il s’agit d’une tâche de classification multiclasse supervisée.

## Architecture

SentimentAI adopte une architecture hybride modulaire progressive orientée pipeline ML. Les notebooks accueillent l’exploration, les modules réutilisables prennent place dans `src/` et les pipelines assembleront ces modules dès qu’un enchaînement devra être automatisé. Chaque composant est créé lorsque son utilisation devient nécessaire.

## Environnement local

Sous Windows, utiliser Python 3.14.6 pour créer l’environnement et installer les dépendances :

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m ipykernel install --sys-prefix --name sentimentai --display-name "Python (SentimentAI)"
```

Si le lanceur `py` ne détecte pas l’installation, utiliser le chemin complet de l’exécutable Python 3.14.6 à la place de `py -3.14`. Avec les extensions Python et Jupyter de VS Code, ouvrir le dossier du projet et utiliser l’environnement `.venv` comme noyau du notebook.

## Documentation

- [Compréhension métier](docs/business_understanding.md)
- [Architecture](docs/architecture.md)
- [Notebook de compréhension des données](notebooks/01_data_understanding.ipynb)

Le projet est au stade de l’initialisation. Les décisions scientifiques sont soumises à la validation du Data Scientist.
