# Résultats du notebook de compréhension des données

## Phase et section

Phase CRISP-DM **Compréhension des données**. La section **2.1** couvre le chargement et l’inspection initiale du jeu de données.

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

## 2.2 — Compréhension de la structure des données

Avec Pandas **3.1.1**, `df.info()` confirme **14 640 lignes et 15 colonnes** et indique une utilisation mémoire de **1,7 Mo**. Les types affichés par `df.dtypes`, les sélections de colonnes et les nombres de valeurs non nulles sont récapitulés ci-dessous.

| Colonne | Type Pandas | Valeurs non nulles |
| --- | --- | ---: |
| `tweet_id` | `int64` | 14 640 |
| `airline_sentiment` | `str` | 14 640 |
| `airline_sentiment_confidence` | `float64` | 14 640 |
| `negativereason` | `str` | 9 178 |
| `negativereason_confidence` | `float64` | 10 522 |
| `airline` | `str` | 14 640 |
| `airline_sentiment_gold` | `str` | 40 |
| `name` | `str` | 14 640 |
| `negativereason_gold` | `str` | 32 |
| `retweet_count` | `int64` | 14 640 |
| `text` | `str` | 14 640 |
| `tweet_coord` | `str` | 1 019 |
| `tweet_created` | `str` | 14 640 |
| `tweet_location` | `str` | 9 907 |
| `user_timezone` | `str` | 9 820 |

- `df.select_dtypes(include="number")` sélectionne **4 colonnes numériques**, dont deux de type `int64` et deux de type `float64`. Le champ `tweet_id` est stocké comme un entier et sert d’identifiant.
- `df.select_dtypes(include=["object", "string", "category"])` sélectionne **11 colonnes**, toutes de type `str`. Aucune colonne n’a le type `category`.
