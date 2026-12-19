# SentimentAI — Compréhension des données

## Chargement des données

Le fichier `Tweets.csv` contient **14 640 lignes** et **15 colonnes**.

## Structure des données

Pandas identifie **11 colonnes textuelles** et **4 colonnes numériques**.

| Colonne | Type Pandas |
| --- | --- |
| `tweet_id` | `int64` |
| `airline_sentiment` | `str` |
| `airline_sentiment_confidence` | `float64` |
| `negativereason` | `str` |
| `negativereason_confidence` | `float64` |
| `airline` | `str` |
| `airline_sentiment_gold` | `str` |
| `name` | `str` |
| `negativereason_gold` | `str` |
| `retweet_count` | `int64` |
| `text` | `str` |
| `tweet_coord` | `str` |
| `tweet_created` | `str` |
| `tweet_location` | `str` |
| `user_timezone` | `str` |

## Sélection des variables

Le modèle utilise le texte du tweet (`text`) pour prédire le sentiment (`airline_sentiment`). Les 13 autres colonnes sont exclues de la modélisation.
