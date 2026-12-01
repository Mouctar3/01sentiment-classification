# Résultats du notebook de compréhension des données

## Phase et section

Phase CRISP-DM **Compréhension des données**. Section actuelle **Chargement et inspection initiale du jeu de données**.

## Dimensions

Le notebook affiche **14 640 lignes et 15 colonnes**.

## Colonnes

1. `tweet_id`
2. `airline_sentiment`
3. `airline_sentiment_confidence`
4. `negativereason`
5. `negativereason_confidence`
6. `airline`
7. `airline_sentiment_gold`
8. `name`
9. `negativereason_gold`
10. `retweet_count`
11. `text`
12. `tweet_coord`
13. `tweet_created`
14. `tweet_location`
15. `user_timezone`

## Opérations réalisées

- Importation de pandas et résolution du chemin relatif du fichier CSV avec `pathlib`.
- Chargement du CSV dans un DataFrame avec `pd.read_csv()`.
- Affichage des cinq premières lignes avec `df.head()`.
- Affichage des dimensions avec `df.shape` et des noms de colonnes avec `df.columns.tolist()`.

## Erreurs

Aucune erreur dans les sorties enregistrées du notebook.
