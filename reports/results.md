# SentimentAI — Compréhension des données

L’objectif est de prédire `airline_sentiment` à partir de `text` uniquement. Les chiffres décrivent les annotations brutes, avant préparation des données.

## Analyses étudiées

### Structure et complétude

Le CSV contient **14 640 lignes et 15 colonnes**, dont 11 textuelles et 4 numériques. Les 14 640 lignes ont un texte et un sentiment.

| Colonne | Effectif total | Valeurs manquantes | Taux (%) |
| --- | ---: | ---: | ---: |
| `negativereason_gold` | 14 640 | 14 608 | 99,78 |
| `airline_sentiment_gold` | 14 640 | 14 600 | 99,73 |
| `tweet_coord` | 14 640 | 13 621 | 93,04 |
| `negativereason` | 14 640 | 5 462 | 37,31 |
| `user_timezone` | 14 640 | 4 820 | 32,92 |
| `tweet_location` | 14 640 | 4 733 | 32,33 |
| `negativereason_confidence` | 14 640 | 4 118 | 28,13 |
| `tweet_id` | 14 640 | 0 | 0,00 |
| `airline_sentiment` | 14 640 | 0 | 0,00 |
| `airline_sentiment_confidence` | 14 640 | 0 | 0,00 |
| `airline` | 14 640 | 0 | 0,00 |
| `name` | 14 640 | 0 | 0,00 |
| `retweet_count` | 14 640 | 0 | 0,00 |
| `text` | 14 640 | 0 | 0,00 |
| `tweet_created` | 14 640 | 0 | 0,00 |

### Sélection des variables et fuite de cible

| Variable | Type | Signification | Rôle |
|---|---|---|---|
| `text` | `str` | Texte du tweet (X) | Entrée |
| `airline_sentiment` | `str` | Sentiment à prédire (y) | Cible |
| `tweet_id` | `int64` | Identifiant du tweet | Identifiant |
| `name` | `str` | Compte auteur | Identifiant |
| `airline` | `str` | Compagnie aérienne | Contexte |
| `retweet_count` | `int64` | Nombre de retweets | Contexte |
| `tweet_coord` | `str` | Coordonnées géographiques | Contexte |
| `tweet_created` | `str` | Date et heure de publication | Contexte |
| `tweet_location` | `str` | Localisation déclarée | Contexte |
| `user_timezone` | `str` | Fuseau horaire déclaré | Contexte |
| `airline_sentiment_confidence` | `float64` | Confiance dans le sentiment annoté | Annotation à exclure de X |
| `negativereason` | `str` | Motif du sentiment négatif | Annotation à exclure de X |
| `negativereason_confidence` | `float64` | Confiance dans le motif annoté | Annotation à exclure de X |
| `airline_sentiment_gold` | `str` | Sentiment de référence | Annotation à exclure de X |
| `negativereason_gold` | `str` | Motif négatif de référence | Annotation à exclure de X |

Le motif est renseigné pour les **9 178** annotations négatives et absent pour les **3 099** neutres et les **2 363** positives. Supprimer les lignes sans motif éliminerait ces deux classes. Exclure les cinq variables d’annotation des entrées du modèle.

### Doublons et sentiments divergents

Les occurrences excédentaires excluent la première ligne de chaque groupe. Les observations en groupe l’incluent. Les deux taux portent sur les 14 640 lignes.

| Critère | Occurrences excédentaires | Taux (%) | Observations en groupe | Taux (%) |
| --- | ---: | ---: | ---: | ---: |
| Lignes complètes | 36 | 0,25 | 72 | 0,49 |
| Textes strictement identiques | 213 | 1,45 | 400 | 2,73 |
| Couples `text` et `airline_sentiment` | 188 | 1,28 | 354 | 2,42 |

Les **36 répétitions de lignes complètes** (0,25 %) ne couvrent qu’une partie des répétitions de texte. Pour éviter de surestimer les performances, garder dans la même partition toutes les occurrences de chaque texte répété (**400 lignes**, soit 2,73 %).

Parmi les **14 427 textes distincts**, **25** (0,17 %) portent plusieurs sentiments. Examiner leur contexte avant de trancher, car le modèle reçoit une entrée identique pour des cibles différentes.

### Unicité des identifiants

| Mesure | Effectif | Taux sur les lignes (%) |
| --- | ---: | ---: |
| Lignes du jeu de données | 14 640 | 100,00 |
| Identifiants renseignés | 14 640 | 100,00 |
| Identifiants manquants | 0 | 0,00 |
| Identifiants distincts | 14 485 | 98,94 |
| Identifiants présents une seule fois | 14 330 | 97,88 |
| Identifiants répétés | 155 | 1,06 |
| Répétitions excédentaires | 155 | 1,06 |
| Observations en groupe | 310 | 2,12 |

Le tableau suivant compare les annotations au sein des 155 identifiants répétés.

| Texte | Sentiment | Identifiants répétés | Taux (%) |
| --- | --- | ---: | ---: |
| Identique | Identique | 137 | 88,39 |
| Identique | Différent | 18 | 11,61 |
| Différent | Identique | 0 | 0,00 |
| Différent | Différent | 0 | 0,00 |

Sur **14 485 identifiants distincts**, **155** apparaissent deux fois et regroupent **310 lignes** (2,12 %). Le texte concorde dans chaque paire, mais le sentiment diverge dans **18 paires** (11,61 %).

Lors de la préparation, retenir une observation par identifiant pour les **137 paires concordantes** et réexaminer les 18 autres avant de choisir une étiquette.

### Validité et retweets

Les trois classes correspondent aux valeurs attendues, les identifiants sont positifs et les scores de confiance renseignés sont compris entre 0 et 1.

L’étude initiale a relevé **94,76 %** de lignes sans retweet et un maximum de **44** retweets. Avec deux quartiles nuls, la règle interquartile signale même un seul retweet. Les calculs détaillés restent dans l’archive.

## Analyses préparées à étudier

Ces contrôles ont été exécutés et vérifiés. Leur interprétation détaillée reste à étudier.

### Textes et marqueurs

Aucun texte n’est vide ou composé uniquement de blancs. Les mots sont comptés par séparation sur les espaces blancs.

| Mesure | Moyenne | Médiane | P95 | Maximum |
| --- | ---: | ---: | ---: | ---: |
| Caractères | 103,82 | 114 | 144 | 186 |
| Mots | 17,65 | 19 | 27 | 36 |

La longueur médiane atteint 21 mots pour les textes négatifs, contre 14 pour les neutres et les positifs.

| Marqueur présent au moins une fois | Lignes | Part (%) |
| --- | ---: | ---: |
| Mention | 14 640 | 100,00 |
| Hashtag | 2 375 | 16,22 |
| URL | 1 173 | 8,01 |
| Emoji ou pictogramme (approximation) | 487 | 3,33 |

Les catégories se recoupent. La réexécution du code initial avec le motif `#\w+` confirme **2 375** lignes avec hashtag (16,22 %), contre 2 355 (16,09 %) dans le rapport précédent.

### Qualité des annotations

| Sentiment | Confiance moyenne | Médiane | Minimum | Score égal à 1 (%) |
| --- | ---: | ---: | ---: | ---: |
| negative | 0,9334 | 1,0000 | 0,3394 | 80,43 |
| neutral | 0,8233 | 0,9160 | 0,3350 | 49,95 |
| positive | 0,8720 | 1,0000 | 0,3356 | 64,11 |

Les annotations neutres ont la confiance moyenne la plus faible. Ces scores servent exclusivement à l’audit.

### Distribution et déséquilibre

| Sentiment | Effectif | Part (%) |
| --- | ---: | ---: |
| negative | 9 178 | 62,69 |
| neutral | 3 099 | 21,17 |
| positive | 2 363 | 16,14 |

La classe négative compte **3,88 fois** plus de lignes que la classe positive. Prédire systématiquement la classe négative donnerait **62,69 %** d’exactitude sur ce corpus. Cette référence descriptive justifie de suivre aussi le F1 macro lors de la future évaluation.

## Analyses reportées

- Diagnostics détaillés des métadonnées et des retweets, histogrammes, boîtes à moustaches et bornes interquartiles.
- Ponctuation, casse, vocabulaire, profils de désaccord et seuils détaillés de confiance.
- Réputation des compagnies, motifs négatifs, évolution temporelle et associations statistiques.

Le notebook initial reste archivé localement avec ses résultats. Aucune préparation, vectorisation ou modélisation n’a été réalisée.
