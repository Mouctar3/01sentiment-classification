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

`df.info()` confirme **14 640 lignes et 15 colonnes**. Avec Pandas 3.1.1 et le stockage Python des chaînes, `df.info()` affiche **1,7 Mo** et `df.info(memory_usage="deep")` affiche **9,9 Mo** en tenant compte du contenu des chaînes. La valeur de **4,4 Mo** observée dans un autre environnement est compatible avec le stockage des chaînes via PyArrow. Cette configuration reste à confirmer pour l’exécution concernée.

Les types affichés par `df.dtypes`, les sélections de colonnes et les nombres de valeurs non nulles sont récapitulés ci-dessous.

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

## 2.3 — Dictionnaire des variables

Les types informatiques correspondent aux types Pandas observés à la lecture du CSV.

| Variable | Type informatique | Nature | Rôle | Utilisation prévue |
| --- | --- | --- | --- | --- |
| `tweet_id` | `int64` | Identifiant de tweet | Identifiant | Repérer un tweet dans les données sources. Exclu de X. |
| `airline_sentiment` | `str` | Catégorie nominale de sentiment | Cible (y) | Prédire la classe de sentiment et évaluer les prédictions. |
| `airline_sentiment_confidence` | `float64` | Score de confiance de l’annotation de sentiment | Risque de fuite | Exclure de X, car le score renseigne sur l’annotation de la cible. |
| `negativereason` | `str` | Catégorie nominale de motif négatif | Risque de fuite | Exclure de X, car le motif et sa présence peuvent révéler un sentiment négatif. |
| `negativereason_confidence` | `float64` | Score de confiance de l’annotation du motif négatif | Risque de fuite | Exclure de X, car le score et sa présence peuvent renseigner sur l’annotation d’un sentiment négatif. |
| `airline` | `str` | Catégorie nominale de compagnie aérienne | Métadonnée | Décrire la répartition des tweets par compagnie. Exclue de X. |
| `airline_sentiment_gold` | `str` | Catégorie nominale de sentiment de référence | Risque de fuite | Exclure de X, car l’annotation de référence peut révéler directement la classe cible. |
| `name` | `str` | Nom de compte | Identifiant | Repérer les tweets associés au même compte. Exclu de X. |
| `negativereason_gold` | `str` | Catégorie nominale de motif négatif de référence | Risque de fuite | Exclure de X, car le motif de référence peut révéler un sentiment négatif. |
| `retweet_count` | `int64` | Comptage discret de retweets | Métadonnée | Décrire l’engagement associé aux tweets. Exclu de X. |
| `text` | `str` | Texte libre du tweet | Variable explicative (X) | Fournir l’unique entrée du modèle de classification. |
| `tweet_coord` | `str` | Coordonnées géographiques stockées sous forme de texte | Métadonnée | Décrire la disponibilité des coordonnées. Exclues de X. |
| `tweet_created` | `str` | Horodatage stocké sous forme de texte | Métadonnée | Documenter le contexte temporel de publication. Exclu de X. |
| `tweet_location` | `str` | Localisation déclarée en texte libre | Métadonnée | Décrire la couverture géographique déclarée. Exclue de X. |
| `user_timezone` | `str` | Catégorie nominale de fuseau horaire déclaré | Métadonnée | Décrire la répartition par fuseau horaire déclaré. Exclu de X. |

La sélection prévue est **X = `text`** et **y = `airline_sentiment`**. La sélection est documentée ici. Le DataFrame conserve ses 15 colonnes originales et aucune transformation n’est appliquée.

### 2.4.1 — Valeurs manquantes

Les taux par colonne sont calculés sur les 14 640 lignes. Le tableau est trié par taux décroissant.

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

Pour `negativereason`, le taux est calculé au sein de chaque classe de sentiment.

| Sentiment | Effectif total | Valeurs manquantes | Taux (%) |
| --- | ---: | ---: | ---: |
| `negative` | 9 178 | 0 | 0,00 |
| `neutral` | 3 099 | 3 099 | 100,00 |
| `positive` | 2 363 | 2 363 | 100,00 |

Aucune valeur manquante dans `text` ni dans `airline_sentiment`. `negativereason` est absent pour tous les tweets neutres et positifs et est renseigné pour les **9 178 tweets négatifs**. La présence du motif renseigne donc sur le sentiment et confirme le risque de fuite documenté en section 2.3.

Aucune valeur n’a été supprimée ni remplacée.

### 2.4.2 — Analyse des doublons

Les doublons complets coïncident sur toutes les colonnes. Les textes sont comparés tels qu’ils figurent dans le CSV. Pour chaque critère, les occurrences excédentaires comptent les lignes au-delà de la première dans chaque groupe. Les observations en groupe incluent aussi la première ligne. Les deux taux sont calculés sur les 14 640 lignes.

| Critère | Occurrences excédentaires | Taux (%) | Observations en groupe | Taux (%) |
| --- | ---: | ---: | ---: | ---: |
| Lignes complètes | 36 | 0,25 | 72 | 0,49 |
| Textes strictement identiques | 213 | 1,45 | 400 | 2,73 |
| Couples `text` et `airline_sentiment` | 188 | 1,28 | 354 | 2,42 |

Parmi les **14 427 textes distincts**, **25** sont associés à plusieurs sentiments, soit **0,17 %**.

Le notebook contient un graphique comparatif des taux par critère.

**Conclusion scientifique.** Les doublons complets représentent 36 occurrences excédentaires (0,25 % des lignes), tandis que 400 observations (2,73 %) partagent leur texte exact avec au moins une autre ligne. Comme le modèle utilise uniquement `text`, une répartition aléatoire par ligne pourrait placer le même texte dans l’entraînement et dans l’évaluation et conduire à des scores trop optimistes. Pour les 25 textes associés à plusieurs sentiments (0,17 % des textes distincts), la même entrée correspond à des cibles différentes. Le texte seul ne permet pas de résoudre ces divergences.

**Recommandations pour la préparation des données.**

- Dans une copie de travail, conserver une seule occurrence de chaque ligne strictement identique. Pour les tweets distincts qui partagent le même texte et le même sentiment, comparer les résultats avec et sans déduplication par couple `text` et `airline_sentiment` afin d’évaluer le poids des répétitions.
- Examiner les 25 textes aux sentiments divergents à l’aide du contexte disponible et documenter les décisions. Si le contexte ne permet pas de trancher, comparer les résultats avec et sans ces groupes, sans réattribuer les étiquettes automatiquement.
- Répartir les observations par groupes de texte exact. Affecter chaque groupe en entier à l’entraînement, à la validation ou au test, y compris en validation croisée. Vérifier l’absence de texte commun entre les partitions et contrôler la répartition des classes.

Ces recommandations sont prospectives. Le CSV source et le DataFrame d’analyse sont conservés tels quels.

### 2.4.3 — Analyse de l’unicité des identifiants `tweet_id`

Les répétitions excédentaires comptent les occurrences au-delà de la première pour chaque identifiant. Les observations en groupe incluent toutes les lignes des identifiants répétés. Les taux du premier tableau sont calculés sur les 14 640 lignes.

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

Les textes sont comparés à l’identique. Chaque identifiant répété compte une fois dans le tableau de cohérence. Les taux sont calculés sur les 155 identifiants répétés.

| Texte | Sentiment | Identifiants répétés | Taux (%) |
| --- | --- | ---: | ---: |
| Identique | Identique | 137 | 88,39 |
| Identique | Différent | 18 | 11,61 |
| Différent | Identique | 0 | 0,00 |
| Différent | Différent | 0 | 0,00 |

Le notebook contient un graphique comparant les taux de répétitions excédentaires et d’observations en groupe.

Le notebook contient aussi deux graphiques en anneau. Le premier répartit les **14 640 lignes** entre les **14 330** dont l’identifiant apparaît une seule fois (97,88 %) et les **310** dont l’identifiant est répété (2,12 %). Le second montre la cohérence pour chacun des **155 identifiants répétés**. Le texte et le sentiment sont identiques pour **137** groupes (88,39 %), tandis que **18** groupes (11,61 %) ont un texte identique et des sentiments différents.

**Conclusion scientifique.** Les 14 640 lignes contiennent 14 485 `tweet_id` distincts. Les 155 identifiants répétés regroupent 310 lignes (2,12 %). Le texte est identique au sein de chacun de ces groupes, mais le sentiment diffère pour 18 identifiants (11,61 % des identifiants répétés). `tweet_id` identifie donc le tweet, tandis que plusieurs lignes peuvent représenter ce même tweet avec des annotations divergentes.

**Recommandations.**

- Dans une copie de travail destinée à la modélisation, conserver une observation par `tweet_id` lorsque le texte et le sentiment concordent. Vérifier ensuite l’unicité de la clé et documenter les effectifs avant et après traitement.
- Réexaminer les 18 groupes aux sentiments divergents à partir des annotations et du contexte disponibles. Documenter tout arbitrage. Si le désaccord persiste, signaler ces groupes et comparer les résultats avec et sans eux, sans choisir automatiquement une étiquette.
- Tant que des identifiants répétés subsistent, garder toutes les lignes d’un même `tweet_id` dans une seule partition et vérifier qu’aucun identifiant n’est partagé entre entraînement, validation et test. Appliquer aussi le regroupement par texte exact recommandé en section 2.4.2.

### 2.4.4 — Validité et cohérence des données

Les contrôles vérifient les trois classes de sentiment autorisées (`negative`, `neutral`, `positive`), les deux scores de confiance dans l’intervalle [0, 1], la positivité de `tweet_id`, le caractère entier et non négatif de `retweet_count`, les six compagnies attendues (American, Delta, Southwest, United, US Airways et Virgin America) et la validité de `tweet_created` au format du CSV avec décalage horaire.

Chaque valeur est comptée comme valide, invalide ou manquante. Les pourcentages ont pour dénominateur les **14 640 lignes**.

| Variable | Valides | Valides (%) | Invalides | Invalides (%) | Manquantes | Manquantes (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `airline_sentiment` | 14 640 | 100,00 | 0 | 0,00 | 0 | 0,00 |
| `airline_sentiment_confidence` | 14 640 | 100,00 | 0 | 0,00 | 0 | 0,00 |
| `negativereason_confidence` | 10 522 | 71,87 | 0 | 0,00 | 4 118 | 28,13 |
| `tweet_id` | 14 640 | 100,00 | 0 | 0,00 | 0 | 0,00 |
| `retweet_count` | 14 640 | 100,00 | 0 | 0,00 | 0 | 0,00 |
| `airline` | 14 640 | 100,00 | 0 | 0,00 | 0 | 0,00 |
| `tweet_created` | 14 640 | 100,00 | 0 | 0,00 | 0 | 0,00 |

Pour le contrôle de cohérence, un motif négatif est attendu pour `negative` et doit être absent pour `neutral` ou `positive`. Un sentiment manquant ou hors des classes autorisées rend le contrôle non évaluable.

| Sentiment | Compatibles | Incompatibles | Non évaluables |
| --- | ---: | ---: | ---: |
| `negative` | 9 178 | 0 | 0 |
| `neutral` | 3 099 | 0 | 0 |
| `positive` | 2 363 | 0 | 0 |

Le notebook contient un graphique en barres des taux d’invalidité par variable et un graphique en barres empilées des effectifs de cohérence par sentiment.

**Conclusion scientifique.** Aucune valeur renseignée n’enfreint les sept règles de validité contrôlées. Les 4 118 valeurs absentes de `negativereason_confidence` (28,13 %) relèvent des données manquantes. Sur les 14 640 lignes, la présence du motif négatif correspond exactement à la classe `negative`. Cette concordance permet de retrouver la classe négative à partir de la seule présence du motif et crée un risque de fuite de la cible si cette information entre dans le modèle.

**Recommandations.**

- Rejouer les contrôles de domaine et de cohérence à chaque import. Comptabiliser séparément les valeurs manquantes et invalides, puis examiner les écarts à la règle sentiment–motif avant toute correction dans une copie de travail.
- Pour la classification, limiter les entrées à `text` et utiliser `airline_sentiment` comme cible. Exclure des entrées le motif négatif, les scores de confiance, les annotations de référence et les indicateurs de présence ou d’absence dérivés de ces champs.
- Vérifier la liste effective des entrées du pipeline et ajuster les transformations apprises sur l’entraînement uniquement, puis les appliquer à la validation et au test.

### 2.4.5 — Analyse des valeurs aberrantes

L’analyse porte sur les trois variables numériques ci-dessous. Les statistiques et les taux utilisent les valeurs renseignées de chaque variable. Les valeurs manquantes sont comptabilisées séparément.

| Variable | Renseignées | Manquantes | Moyenne | Écart-type | Min. | Q1 | Médiane (Q2) | Q3 | P90 | P95 | P99 | Max. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `retweet_count` | 14 640 | 0 | 0,0827 | 0,7458 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 1,0000 | 1,0000 | 44,0000 |
| `airline_sentiment_confidence` | 14 640 | 0 | 0,9002 | 0,1628 | 0,3350 | 0,6923 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |
| `negativereason_confidence` | 10 522 | 4 118 | 0,6383 | 0,3304 | 0,0000 | 0,3606 | 0,6706 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | 1,0000 |

La règle IQR signale les valeurs strictement en dehors de l’intervalle entre Q1 − 1,5 × IQR et Q3 + 1,5 × IQR.

| Variable | IQR | IQR nul | Borne basse | Borne haute | Sous la borne | Au-dessus de la borne | Atypiques | Taux (%) |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `retweet_count` | 0,0000 | Oui | 0,00000 | 0,00000 | 0 | 767 | 767 | 5,24 |
| `airline_sentiment_confidence` | 0,3077 | Non | 0,23075 | 1,46155 | 0 | 0 | 0 | 0,00 |
| `negativereason_confidence` | 0,6394 | Non | -0,59850 | 1,95910 | 0 | 0 | 0 | 0,00 |

| Variable | Valeur | Effectif | Renseignées | Taux (%) |
| --- | ---: | ---: | ---: | ---: |
| `retweet_count` | 0 | 13 873 | 14 640 | 94,76 |
| `airline_sentiment_confidence` | 1 | 10 445 | 14 640 | 71,35 |
| `negativereason_confidence` | 1 | 3 436 | 10 522 | 32,66 |

Pour les retweets, Q1 et Q3 valent zéro. Les bornes coïncident donc à zéro et la règle signale mécaniquement toute valeur positive. Pour les scores de confiance, les bornes théoriques peuvent sortir de l’intervalle autorisé [0, 1]. Ces seuils décrivent la distribution et ne remplacent pas les contrôles de validité de la section 2.4.4.

Le notebook contient les histogrammes et les boîtes à moustaches sur l’échelle d’origine, un histogramme des retweets transformés par `log1p` pour la seule visualisation et un graphique comparatif des taux IQR qui distingue le cas où l’IQR est nul.

**Retweets strictement positifs**

Le filtre `retweet_count > 0` sert uniquement à décrire les observations qui ont au moins un retweet. Sur l’ensemble des lignes, Q1 et Q3 valent zéro. L’IQR est donc nul et les deux bornes coïncident à zéro. La règle signale alors toute valeur positive sans distinguer un seul retweet d’un nombre élevé. Le tableau et les graphiques ci-dessous décrivent le sous-ensemble positif sur l’échelle d’origine. L’IQR reste nul parmi les valeurs positives, car Q1 et Q3 valent tous deux 1. Sur ce sous-ensemble, la règle signalerait donc tout compte supérieur à 1.

| Statistique | Retweets strictement positifs |
| --- | ---: |
| Effectif | 767 |
| Moyenne | 1,58 |
| Écart-type | 2,88 |
| Minimum | 1 |
| Q1 | 1 |
| Médiane (Q2) | 1 |
| Q3 | 1 |
| P90 | 2 |
| P95 | 3,70 |
| P99 | 12,36 |
| Maximum | 44 |
| IQR | 0 |
| Observations avec un seul retweet | 640 |
| Part avec un seul retweet (%) | 83,44 |

Le notebook contient un histogramme par nombre entier de retweets et une boîte à moustaches sur la même échelle.

**Conclusion scientifique.** Les zéros dominent la distribution des retweets (94,76 %). Parmi les 767 observations positives, 83,44 % ont un seul retweet, tandis que le maximum atteint 44. Cette concentration et la queue à droite expliquent pourquoi le signalement IQR sur l’ensemble des lignes ne distingue pas les tweets peu relayés des tweets très relayés. Les scores de confiance sont concentrés à 1 et restent dans leur domaine valide. Les valeurs manquantes du score de confiance du motif relèvent d’un contrôle distinct.

**Recommandations.**

- Conserver les zéros et les retweets positifs dans les données. Pour décrire l’engagement, rapporter séparément la proportion de zéros et les quantiles parmi les retweets positifs.
- Examiner les retweets les plus élevés dans leur contexte si une vérification est nécessaire. Éviter toute suppression ou tout plafonnement automatique fondé sur un IQR nul.
- Pour les scores de confiance, suivre séparément la concentration à 1, les valeurs manquantes et les violations de l’intervalle [0, 1]. Garder ces scores hors des entrées du modèle conformément à la section 2.4.4.

### 2.4.6 — Qualité des textes et des annotations

Les 14 640 lignes contiennent un texte avec au moins un caractère non blanc. Le contrôle relève 0 texte manquant, 0 chaîne vide et 0 texte constitué uniquement de caractères blancs.

**Longueurs des textes**

Les longueurs en caractères comptent les points de code Unicode, espaces compris. Les longueurs en mots comptent les suites de caractères non blancs séparées par des caractères blancs.

| Longueur | Effectif | Moyenne | Écart-type | Min. | P5 | Q1 | Médiane | Q3 | P90 | P95 | P99 | Max. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Caractères | 14 640 | 103,82 | 36,28 | 12 | 33,95 | 77 | 114 | 136 | 140 | 144 | 152 | 186 |
| Mots | 14 640 | 17,65 | 6,88 | 2 | 5,00 | 12 | 19 | 23 | 26 | 27 | 29 | 36 |

La règle IQR de la section 2.4.5 signale les longueurs strictement au-dessous de Q1 − 1,5 × IQR ou au-dessus de Q3 + 1,5 × IQR.

| Longueur | Borne basse | Borne haute | Sous la borne | Au-dessus de la borne | Total | Part (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Caractères | -11,5 | 224,5 | 0 | 0 | 0 | 0,00 |
| Mots | -4,5 | 39,5 | 0 | 0 | 0 | 0,00 |

**Marqueurs dans les textes**

Les effectifs comptent les textes présentant au moins une occurrence. Les indicateurs peuvent se cumuler. Les URL commencent par `http://`, `https://` ou `www.`. Le repérage des emojis utilise des plages Unicode et des séquences usuelles et peut inclure certains pictogrammes. La ponctuation Unicode inclut notamment le signe `@` des mentions.

| Marqueur | Effectif | Part des textes (%) |
| --- | ---: | ---: |
| URL | 1 173 | 8,01 |
| Mentions | 14 640 | 100,00 |
| Hashtags | 2 355 | 16,09 |
| Emojis | 487 | 3,33 |
| Ponctuation | 14 640 | 100,00 |
| Majuscules | 14 159 | 96,71 |

Parmi les lettres, la part médiane de majuscules par texte est de 6,42 %. Le troisième quartile vaut 10,00 % et le 95e percentile 18,92 %.

**Confiance par sentiment**

Le tableau compare le score de confiance de l’annotation de sentiment sur les lignes renseignées.

| Sentiment | Effectif | Moyenne | Médiane | Q1 | Q3 | Minimum | Score à 1 (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| negative | 9 178 | 0,9334 | 1,0000 | 1,0000 | 1,0000 | 0,3394 | 80,43 |
| neutral | 3 099 | 0,8233 | 0,9160 | 0,6661 | 1,0000 | 0,3350 | 49,95 |
| positive | 2 363 | 0,8720 | 1,0000 | 0,6775 | 1,0000 | 0,3356 | 64,11 |

**Profils des divergences d’annotation**

Les textes divergents sont comptés une fois par texte exact. Le premier groupe rassemble les textes dont au moins un identifiant porte plusieurs sentiments. Dans le second, les divergences apparaissent uniquement entre identifiants distincts.

| Combinaison de sentiments | Avec identifiant divergent | Entre identifiants uniquement |
| --- | ---: | ---: |
| negative / neutral | 4 | 0 |
| negative / positive | 4 | 0 |
| neutral / positive | 10 | 7 |

Pour chaque texte, l’écart est calculé entre les deux meilleurs scores maximaux attribués à des sentiments distincts. Un écart nul indique une égalité.

| Périmètre | Textes | Écarts renseignés | Écart médian | Écart max. | Ex æquo | Deux sentiments à 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Avec identifiant divergent | 18 | 18 | 0,3221 | 0,3734 | 2 | 2 |
| Entre identifiants uniquement | 7 | 7 | 0,3235 | 0,3407 | 0 | 0 |

Les deux égalités concernent des identifiants divergents et opposent des sentiments dont les scores maximaux valent tous deux 1. Le notebook détaille les écarts par texte et contient des histogrammes, des boîtes à moustaches et des graphiques comparatifs pour les longueurs, les marqueurs, la confiance par sentiment et les divergences.

**Longueurs par sentiment**

Les statistiques sont calculées sur les textes bruts. Le notebook compare les distributions par sentiment avec deux boîtes à moustaches.

*Caractères*

| Sentiment | Effectif | Moyenne | Écart-type | Q1 | Médiane | Q3 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| negative | 9 178 | 113,95 | 30,72 | 96 | 126 | 138 | 146 |
| neutral | 3 099 | 87,36 | 37,68 | 57 | 87 | 123 | 140 |
| positive | 2 363 | 86,08 | 39,48 | 52 | 86 | 124 | 140 |

*Mots*

| Sentiment | Effectif | Moyenne | Écart-type | Q1 | Médiane | Q3 | P95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| negative | 9 178 | 19,69 | 5,94 | 16 | 21 | 24 | 27 |
| neutral | 3 099 | 14,41 | 6,96 | 9 | 14 | 20 | 26 |
| positive | 2 363 | 14,01 | 7,04 | 8 | 14 | 20 | 25 |

**Ponctuation et majuscules hors mentions et URL**

Les mentions et les URL sont remplacées temporairement par une espace. Les signes ! et ? en fin d’URL sont traités comme ponctuation du texte par convention. Une répétition comprend au moins deux signes expressifs contigus, identiques ou mixtes. Les catégories peuvent se cumuler.

| Ponctuation | Effectif | Part (%) |
| --- | ---: | ---: |
| Exclamation (!) | 3 226 | 22,04 |
| Interrogation (?) | 3 675 | 25,10 |
| Exclamations répétées | 605 | 4,13 |
| Interrogations répétées | 282 | 1,93 |
| Séquence mixte | 210 | 1,43 |
| Toute répétition | 1 019 | 6,96 |

Les pourcentages de textes avec une majuscule portent sur les textes qui contiennent au moins une lettre après masquage. Les médianes et P95 décrivent la part des lettres majuscules par texte.

| Sentiment | Textes avec une lettre | Textes avec une majuscule | Médiane parmi les lettres (%) | P95 parmi les lettres (%) | Avec une majuscule (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| negative | 9 178 | 7 959 | 3,45 | 13,64 | 86,72 |
| neutral | 3 099 | 2 610 | 5,26 | 21,45 | 84,22 |
| positive | 2 363 | 1 993 | 4,84 | 19,10 | 84,34 |

**Contenu après masquage**

| Sentiment | Vide ou blanc | Non blanc sans caractère alphanumérique | Avec caractère alphanumérique |
| --- | ---: | ---: | ---: |
| negative | 0 | 0 | 9 178 |
| neutral | 0 | 0 | 3 099 |
| positive | 0 | 0 | 2 363 |
| Total | 0 | 0 | 14 640 |

**Scores de confiance faibles**

Les seuils sont stricts. Le seuil de 0,50 repère la moitié inférieure de l’échelle, 2/3 fournit une borne intermédiaire et 0,80 vérifie l’effet d’une définition plus large. Les taux utilisent les scores renseignés de chaque sentiment.

| Sentiment | < 0,50 | < 2/3 | < 0,80 |
| --- | ---: | ---: | ---: |
| negative | 63 (0,69 %) | 864 (9,41 %) | 1 786 (19,46 %) |
| neutral | 102 (3,29 %) | 787 (25,40 %) | 1 549 (49,98 %) |
| positive | 71 (3,00 %) | 425 (17,99 %) | 846 (35,80 %) |

| Sentiment | [0 ; 0,50[ | [0,50 ; 2/3[ | [2/3 ; 0,80[ | [0,80 ; 1] |
| --- | ---: | ---: | ---: | ---: |
| negative | 63 | 801 | 922 | 7 392 |
| neutral | 102 | 685 | 762 | 1 550 |
| positive | 71 | 354 | 421 | 1 517 |

Le notebook présente les proportions par tranche dans un graphique en barres empilées.

**Conclusion scientifique**

Les 14 640 textes sont renseignés et conservent tous au moins une lettre après masquage des mentions et des URL. Aucune longueur brute n’est atypique selon la règle IQR globale. Les textes négatifs sont généralement plus longs (126 caractères et 21 mots en médiane) que les textes neutres (87 caractères et 14 mots) et positifs (86 caractères et 14 mots). Les distributions se recouvrent.

Après masquage, 25,10 % des textes contiennent un point d’interrogation, 22,04 % un point d’exclamation et 6,96 % une suite d’au moins deux de ces signes. La part de textes contenant une majuscule passe de 96,71 % sur le texte brut à 85,81 % après masquage. Dans le contenu ainsi obtenu, la part médiane des lettres majuscules va de 3,45 % pour les textes négatifs à 5,26 % pour les textes neutres.

Les annotations neutres ont la plus forte proportion de scores faibles aux trois seuils. À 2/3, cette proportion atteint 25,40 % pour le neutre, 17,99 % pour le positif et 9,41 % pour le négatif. Deux textes associés à un identifiant divergent présentent des sentiments différents qui obtiennent chacun un score maximal de 1. La capacité des scores à signaler une erreur demanderait une vérification sur des exemples réannotés.

**Recommandations finales**

- Examiner manuellement un échantillon d’annotations sous 2/3 dans chaque sentiment et les deux cas ex æquo à 1. Inclure des exemples au-dessus du seuil pour estimer ce que ce repère laisse de côté. Documenter l’arbitrage et conserver les annotations originales.
- Garder les groupes de textes identiques et d’identifiants répétés dans une seule partition. Comparer les performances par sentiment et par tranche de longueur pour vérifier si les résultats dépendent de ces différences de distribution.
- Évaluer la ponctuation expressive et la casse sur une copie de travail. Si le masquage entre dans le pipeline, rejouer le contrôle du contenu alphanumérique à chaque import et consigner les cas signalés. Réserver les scores de confiance à l’audit des annotations.

### 2.4.7 — Synthèse générale de la qualité des données

La synthèse reprend les contrôles des sections 2.4.1 à 2.4.6 sur 14 640 lignes. Les effectifs par ligne, par texte distinct et par identifiant répété décrivent des unités différentes. Plusieurs indicateurs concernent les mêmes observations.

| Section | Dimension | Résultat observé | Périmètre |
| --- | --- | --- | --- |
| 2.4.1, 2.4.6 | Complétude de l’entrée et de la cible | 0 texte manquant, vide ou uniquement blanc. 0 sentiment manquant. Après masquage des mentions et URL, 0 texte sans caractère alphanumérique. | 14 640 lignes |
| 2.4.1 | Données manquantes | Motif négatif absent sur 5 462 lignes (37,31 %), score du motif absent sur 4 118 lignes (28,13 %). Coordonnées absentes sur 13 621 lignes (93,04 %). | 14 640 lignes par variable |
| 2.4.2 | Répétitions | 36 doublons complets excédentaires (0,25 %). 400 lignes partagent leur texte exact (2,73 %). | 14 640 lignes |
| 2.4.3 | Identifiants | 14 485 identifiants distincts. Les 155 identifiants répétés regroupent 310 lignes (2,12 %). Le texte est identique au sein de chaque groupe. | 14 640 lignes |
| 2.4.4 | Validité et cohérence | 0 valeur renseignée invalide pour les sept variables contrôlées. 0 incompatibilité entre le sentiment et la présence du motif négatif. | Valeurs renseignées par variable. 14 640 lignes pour le contrôle de cohérence. |
| 2.4.4 | Fuite de la cible | Le motif est présent pour les 9 178 lignes négatives et absent pour les 5 462 lignes neutres ou positives. Sa présence permet de retrouver exactement l’appartenance à la classe négative. | 14 640 lignes |
| 2.4.5 | Distribution des retweets | 13 873 zéros (94,76 %). La règle IQR globale signale les 767 observations positives (5,24 %), car ses deux bornes valent zéro. | 14 640 lignes |
| 2.4.6 | Longueurs | 0 longueur atypique selon l’IQR global. Les textes négatifs ont une médiane de 126 caractères et 21 mots, contre 87 et 14 pour les neutres et 86 et 14 pour les positifs. | 14 640 lignes, puis lignes de chaque sentiment |
| 2.4.6 | Marqueurs hors mentions et URL | 25,10 % des textes contiennent un point d’interrogation, 22,04 % un point d’exclamation et 6,96 % une suite d’au moins deux de ces signes. | 14 640 textes renseignés, comptés par ligne |
| 2.4.2, 2.4.3, 2.4.6 | Divergences d’annotation | 25 textes sur 14 427 (0,17 %) portent plusieurs sentiments. 18 identifiants sur 155 (11,61 %) ont des sentiments divergents. Deux textes associés à un identifiant divergent ont deux sentiments au score maximal de 1. | Textes distincts et identifiants répétés, avec recoupement de 18 textes |
| 2.4.5, 2.4.6 | Confiance de l’annotation | 71,35 % des scores de sentiment valent 1. Sous 2/3, les proportions atteignent 25,40 % pour le neutre, 17,99 % pour le positif et 9,41 % pour le négatif. | Scores renseignés, puis scores renseignés par sentiment |

**Tableau de bord**

Le tableau de bord du notebook reprend les contrôles de base, la part des lignes concernées par les répétitions, la concentration des distributions et les scores sous 2/3 par sentiment. Chaque panneau indique son dénominateur. Les répétitions se recoupent.

**Matrice des risques**

La priorité est **critique** quand le risque peut invalider l’évaluation, **élevée** quand il peut altérer la cible ou l’interprétation des performances, **modérée** quand il demande une analyse de sensibilité ou un suivi, et **faible** quand les contrôles actuels justifient une surveillance à l’import. L’exposition décrit le constat dans ce jeu de données et la condition qui déclencherait le risque.

| Famille | Risque | Exposition observée ou condition | Impact sur l’analyse | Priorité |
| --- | --- | --- | --- | --- |
| Fuite de données | Variables dérivées de l’annotation dans les entrées | La présence du motif identifie exactement la classe négative. Les scores et champs de référence décrivent l’annotation. | Évaluation contaminée par des informations sur la cible. | Critique |
| Fuite de données | Texte exact ou identifiant partagé entre partitions | 400 lignes partagent un texte et 310 appartiennent à un identifiant répété. Le risque se matérialise si un groupe traverse les partitions. | Performance d’évaluation potentiellement surestimée. | Critique |
| Annotation | Sentiments divergents pour une même entrée | 25 textes concernés, dont 18 associés à un identifiant divergent. Deux égalités au score 1. | Cibles contradictoires pour le même texte et mesure des performances sensible à l’arbitrage. | Élevée |
| Annotation | Confiance faible inégalement répartie | À 2/3, la proportion est la plus élevée pour le neutre. | Un filtre uniforme modifierait la composition des classes. | Élevée |
| Problème statistique | Répétitions à l’intérieur d’une partition et longueurs différentes selon la classe | 36 copies complètes excédentaires et médianes de longueur distinctes. | Pondération accrue de certains exemples et performances pouvant varier selon la longueur. | Modérée |
| Problème statistique | Distribution des retweets concentrée à zéro | 94,76 % de zéros et IQR global nul. | Suppression injustifiée de valeurs positives avec un filtre IQR automatique. | Modérée |
| Données manquantes | Métadonnées peu renseignées et motif conditionnel au sentiment | 93,04 % de coordonnées absentes et motif absent pour toutes les lignes neutres ou positives. | Couverture limitée des analyses par métadonnée. Risque de fuite si l’absence du motif devient une variable d’entrée. | Modérée |
| Erreurs de données | Texte inexploitable, valeur hors domaine ou incohérence sentiment–motif | Aucun cas détecté pour les contrôles réalisés. | Une régression à l’import peut affecter la préparation des données ou l’entraînement. | Faible |

**Décisions pour la préparation des données**

| Sujet | Décision ou recommandation | Vérification attendue |
| --- | --- | --- |
| Entrées et cible | Utiliser `text` en entrée et `airline_sentiment` comme cible. Réserver motifs, scores de confiance et annotations de référence à l’audit. | Vérifier la liste des entrées après construction du pipeline, y compris les indicateurs dérivés. |
| Partitionnement | Affecter ensemble les lignes reliées par le texte exact ou par l’identifiant. Réutiliser les mêmes groupes en validation croisée et ajuster les transformations apprises sur l’entraînement. | Vérifier zéro texte exact et zéro identifiant commun entre les partitions. Comparer leurs effectifs par classe. |
| Doublons concordants | Retirer les copies strictement identiques dans la copie de préparation. Évaluer séparément l’effet d’une déduplication plus large des textes concordants. | Documenter les effectifs avant et après par classe et par critère. |
| Annotations divergentes et scores faibles | Mettre les cas divergents en revue et échantillonner les scores faibles par sentiment. Conserver les étiquettes originales et comparer les résultats avec et sans les divergences non résolues. | Consigner les arbitrages, traiter explicitement les égalités à 1 et suivre les effectifs par sentiment. |
| Longueurs et retweets | Conserver les valeurs valides et suivre les performances par tranche de longueur. Décrire les retweets positifs séparément si l’engagement est étudié. | Vérifier les distributions après préparation. |
| Texte, métadonnées et validité | Rejouer les contrôles de complétude et de domaine à l’import. Si les mentions et URL sont masquées, contrôler la présence de contenu alphanumérique. | Rapporter séparément les valeurs absentes, invalides et les textes devenus sans contenu. |

**Conclusion scientifique générale**

Les données sont exploitables pour préparer un classifieur de sentiment à partir du texte. Les contrôles réalisés détectent zéro texte inexploitable, zéro sentiment manquant et zéro valeur renseignée hors des domaines testés. Les longueurs par sentiment et la concentration des retweets à zéro décrivent des propriétés de distribution.

La validité de l’évaluation dépend d’abord des entrées et du partitionnement. La présence du motif encode l’appartenance à la classe négative, et des groupes de textes identiques ou d’identifiants répétés peuvent traverser une partition aléatoire par ligne. Les divergences sur des textes identiques, les deux égalités au score maximal et la fréquence plus élevée de scores faibles pour le neutre justifient un audit de l’annotation par sentiment et une analyse de sensibilité. Les résultats de ces contrôles doivent accompagner les futures mesures de performance.

## 2.5 — Statistiques descriptives

Les distributions décrivent les lignes du jeu de données actuel. Les sections 2.5.1 et 2.5.3 utilisent les 14 640 lignes. Les motifs utilisent les 9 178 lignes de sentiment négatif.

### 2.5.1 — Distribution des sentiments

| Sentiment | Effectif | Part (%) |
| --- | ---: | ---: |
| negative | 9 178 | 62,69 |
| neutral | 3 099 | 21,17 |
| positive | 2 363 | 16,14 |

Le notebook présente les effectifs dans un diagramme en barres et les parts dans un graphique en anneau.

### 2.5.2 — Déséquilibre des classes

La classe majoritaire est `negative` (9 178 lignes) et la classe minoritaire `positive` (2 363 lignes). Le ratio majoritaire sur minoritaire vaut **3,88**. Prédire systématiquement `negative` donnerait une accuracy théorique de **62,69 %** sur ces 14 640 lignes. Ce calcul correspond à la part de la classe majoritaire dans le dataset actuel, sans évaluation sur un jeu de test.

### 2.5.3 — Distribution des compagnies aériennes

Le ratio de représentation utilise comme référence Virgin America, la compagnie la moins représentée (504 lignes). United, la plus représentée, compte **7,58 fois** autant de lignes.

| Compagnie | Effectif | Part (%) | Ratio sur la moins représentée |
| --- | ---: | ---: | ---: |
| United | 3 822 | 26,11 | 7,58 |
| US Airways | 2 913 | 19,90 | 5,78 |
| American | 2 759 | 18,85 | 5,47 |
| Southwest | 2 420 | 16,53 | 4,80 |
| Delta | 2 222 | 15,18 | 4,41 |
| Virgin America | 504 | 3,44 | 1,00 |

### 2.5.4 — Distribution des motifs négatifs

| Motif | Effectif | Part (%) |
| --- | ---: | ---: |
| Customer Service Issue | 2 910 | 31,71 |
| Late Flight | 1 665 | 18,14 |
| Can't Tell | 1 190 | 12,97 |
| Cancelled Flight | 847 | 9,23 |
| Lost Luggage | 724 | 7,89 |
| Bad Flight | 580 | 6,32 |
| Flight Booking Problems | 529 | 5,76 |
| Flight Attendant Complaints | 481 | 5,24 |
| longlines | 178 | 1,94 |
| Damaged Luggage | 74 | 0,81 |

Les barres horizontales du notebook affichent les effectifs et les pourcentages, dans l’ordre décroissant des effectifs.

### 2.5.5 — Synthèse descriptive

La part du premier motif est calculée parmi les lignes négatives. Les autres parts du tableau utilisent toutes les lignes.

| Indicateur | Détail | Effectif | Part (%) | Ratio |
| --- | ---: | ---: | ---: | ---: |
| Lignes analysées | Ensemble du dataset | 14 640 | 100,00 | — |
| Sentiment majoritaire | negative | 9 178 | 62,69 | — |
| Sentiment minoritaire | positive | 2 363 | 16,14 | — |
| Déséquilibre des classes | negative / positive | — | — | 3,88 |
| Compagnie la plus représentée | United | 3 822 | 26,11 | — |
| Écart de représentation | United / Virgin America | — | — | 7,58 |
| Motif négatif le plus fréquent | Customer Service Issue | 2 910 | 31,71 | — |

Le tableau de bord du notebook réutilise les distributions des sentiments, des compagnies et des cinq motifs négatifs les plus fréquents. Il reprend aussi le ratio entre classes, le ratio entre les compagnies aux deux extrêmes et l’accuracy théorique majoritaire.

**Conclusion scientifique**

La distribution des sentiments est déséquilibrée. La classe `negative` regroupe 62,69 % des lignes et compte 3,88 fois plus d’observations que la classe `positive`. Une prédiction systématiquement négative aurait donc une accuracy théorique de 62,69 % sur les lignes du corpus actuel. Cette valeur décrit la composition du corpus. La référence majoritaire devra être mesurée séparément sur le jeu de test.

La représentation des compagnies est inégale. United compte 3 822 lignes (26,11 %) et Virgin America 504 (3,44 %), soit un rapport de 7,58. Ces effectifs mesurent la présence des compagnies dans le corpus. La comparaison avec leur trafic ou le volume de plaintes demanderait des données externes.

Parmi les lignes négatives, `Customer Service Issue` arrive en tête (31,71 %), suivi de `Late Flight` (18,14 %) et de `Can't Tell` (12,97 %). Ces pourcentages décrivent les motifs annotés sur ce sous-ensemble. La fréquence de `Can't Tell` justifie d’isoler cette catégorie lors de l’examen des motifs.

**Recommandations**

- Préserver les groupes liés par texte ou par identifiant lors du partitionnement et vérifier la représentation des classes dans chaque partition. Évaluer la référence majoritaire sur le même jeu de test que le modèle et rapporter le F1 macro, le rappel par classe et la matrice de confusion.
- Rapporter les effectifs et les résultats par compagnie. Tenir compte des faibles effectifs pour interpréter les écarts et vérifier la couverture des compagnies dans chaque partition.
- Examiner les exemples des principaux motifs et un échantillon de `Can't Tell`. Conserver les libellés d’origine et réserver les motifs à l’analyse des annotations, hors des entrées du classifieur de sentiment.

## 2.6 — Analyse des relations entre variables

### 2.6.1 — Relation entre compagnie aérienne et sentiment

Les effectifs comptent les lignes du corpus. Les pourcentages sont calculés à l’intérieur de chaque compagnie. La ligne « Total » utilise l’ensemble du corpus. Le sentiment dominant est celui dont l’effectif est le plus élevé dans la compagnie, avec affichage des éventuels ex æquo.

| Compagnie | Negative | Neutral | Positive | Total lignes | Sentiment dominant |
| --- | ---: | ---: | ---: | ---: | --- |
| American | 1 960 (71,04 %) | 463 (16,78 %) | 336 (12,18 %) | 2 759 | negative |
| Delta | 955 (42,98 %) | 723 (32,54 %) | 544 (24,48 %) | 2 222 | negative |
| Southwest | 1 186 (49,01 %) | 664 (27,44 %) | 570 (23,55 %) | 2 420 | negative |
| US Airways | 2 263 (77,69 %) | 381 (13,08 %) | 269 (9,23 %) | 2 913 | negative |
| United | 2 633 (68,89 %) | 697 (18,24 %) | 492 (12,87 %) | 3 822 | negative |
| Virgin America | 181 (35,91 %) | 171 (33,93 %) | 152 (30,16 %) | 504 | negative |
| Total | 9 178 (62,69 %) | 3 099 (21,17 %) | 2 363 (16,14 %) | 14 640 | negative |

Le tableau croisé est calculé avec `pd.crosstab()`. Les totaux par compagnie et par sentiment correspondent aux effectifs observés dans les colonnes source. Les deux marges totalisent **14 640 lignes**. Les parts de chaque compagnie totalisent **100 %** avant arrondi. La ligne « Total » utilise les 14 640 lignes comme dénominateur.

Le notebook contient une carte thermique annotée, des barres empilées à 100 % et un classement graphique des taux négatifs avec le nombre de lignes négatives et le total de chaque compagnie.

**Conclusion scientifique**

Dans le corpus observé, `negative` est le sentiment le plus fréquent pour les six compagnies. Sa part varie de 35,91 % pour Virgin America (181 sur 504) à 77,69 % pour US Airways (2 263 sur 2 913), soit un écart de 41,78 points. Le sentiment négatif reste sous 50 % chez Virgin America, Delta et Southwest. Être en tête des trois catégories correspond alors à une pluralité.

Ces proportions décrivent les tweets collectés et annotés. Les effectifs par compagnie varient de 504 à 3 822 lignes, et le corpus peut sélectionner différemment les usagers, les périodes et les situations de service. Les écarts observés ne permettent pas d’attribuer un effet causal à la compagnie ni d’établir un classement de satisfaction des passagers. Un classifieur pourrait apprendre à associer un nom de compagnie ou un identifiant de compte à la fréquence des sentiments observée dans le corpus.

**Recommandations**

- Rapporter les taux et leurs dénominateurs par compagnie. Pour une comparaison de satisfaction, vérifier la couverture temporelle et le mode de collecte, puis utiliser une population de référence adaptée.
- Conserver le partitionnement par groupes de textes et d’identifiants. Comparer les performances par compagnie et, si la généralisation à des compagnies absentes de l’entraînement fait partie de l’objectif, réaliser une évaluation qui réserve une compagnie entière.
- Comparer les performances avec et sans masquage des noms et comptes des compagnies dans une copie de travail. Utiliser ces écarts pour examiner les raccourcis liés à l’identité de la compagnie.

### 2.6.2 — Relation entre compagnie aérienne et motifs négatifs

Le tableau croisé porte sur les seules lignes de sentiment `negative`. Pour chaque compagnie, le dénominateur est le nombre total de lignes négatives. Les trois premiers motifs sont classés par effectif. En cas d’égalité, l’ordre global des motifs départage les rangs. Les parts par motif se comparent en points de pourcentage entre compagnies.

La catégorie `Can't Tell` indique qu’aucun motif précis n’a été attribué. Elle est incluse dans les totaux et dans le classement complet. Un second classement l’écarte de la liste des motifs classés et conserve le même dénominateur, pour garder des taux comparables.

**Effectifs et parts par compagnie**

Chaque cellule de motif indique l’effectif et la part parmi les lignes négatives de la compagnie. La ligne « Total » utilise l’ensemble des **9 178 lignes négatives**. Les totaux par compagnie et par motif concordent avec les effectifs observés. Aucune de ces lignes n’a de compagnie ou de motif manquant. Les parts totalisent 100 % par compagnie avant arrondi.

| Compagnie | Customer Service Issue | Late Flight | Can't Tell | Cancelled Flight | Lost Luggage | Bad Flight | Flight Booking Problems | Flight Attendant Complaints | longlines | Damaged Luggage | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| American | 768 (39,18 %) | 249 (12,70 %) | 198 (10,10 %) | 246 (12,55 %) | 149 (7,60 %) | 87 (4,44 %) | 130 (6,63 %) | 87 (4,44 %) | 34 (1,73 %) | 12 (0,61 %) | 1 960 |
| Delta | 199 (20,84 %) | 269 (28,17 %) | 186 (19,48 %) | 51 (5,34 %) | 57 (5,97 %) | 64 (6,70 %) | 44 (4,61 %) | 60 (6,28 %) | 14 (1,47 %) | 11 (1,15 %) | 955 |
| Southwest | 391 (32,97 %) | 152 (12,82 %) | 159 (13,41 %) | 162 (13,66 %) | 90 (7,59 %) | 90 (7,59 %) | 61 (5,14 %) | 38 (3,20 %) | 29 (2,45 %) | 14 (1,18 %) | 1 186 |
| US Airways | 811 (35,84 %) | 453 (20,02 %) | 246 (10,87 %) | 189 (8,35 %) | 154 (6,81 %) | 104 (4,60 %) | 122 (5,39 %) | 123 (5,44 %) | 50 (2,21 %) | 11 (0,49 %) | 2 263 |
| United | 681 (25,86 %) | 525 (19,94 %) | 379 (14,39 %) | 181 (6,87 %) | 269 (10,22 %) | 216 (8,20 %) | 144 (5,47 %) | 168 (6,38 %) | 48 (1,82 %) | 22 (0,84 %) | 2 633 |
| Virgin America | 60 (33,15 %) | 17 (9,39 %) | 22 (12,15 %) | 18 (9,94 %) | 5 (2,76 %) | 19 (10,50 %) | 28 (15,47 %) | 5 (2,76 %) | 3 (1,66 %) | 4 (2,21 %) | 181 |
| Total | 2 910 (31,71 %) | 1 665 (18,14 %) | 1 190 (12,97 %) | 847 (9,23 %) | 724 (7,89 %) | 580 (6,32 %) | 529 (5,76 %) | 481 (5,24 %) | 178 (1,94 %) | 74 (0,81 %) | 9 178 |

**Trois premiers motifs par compagnie**

| Compagnie | 1er motif | 2e motif | 3e motif |
| --- | --- | --- | --- |
| American | Customer Service Issue (768 · 39,18 %) | Late Flight (249 · 12,70 %) | Cancelled Flight (246 · 12,55 %) |
| Delta | Late Flight (269 · 28,17 %) | Customer Service Issue (199 · 20,84 %) | Can't Tell (186 · 19,48 %) |
| Southwest | Customer Service Issue (391 · 32,97 %) | Cancelled Flight (162 · 13,66 %) | Can't Tell (159 · 13,41 %) |
| US Airways | Customer Service Issue (811 · 35,84 %) | Late Flight (453 · 20,02 %) | Can't Tell (246 · 10,87 %) |
| United | Customer Service Issue (681 · 25,86 %) | Late Flight (525 · 19,94 %) | Can't Tell (379 · 14,39 %) |
| Virgin America | Customer Service Issue (60 · 33,15 %) | Flight Booking Problems (28 · 15,47 %) | Can't Tell (22 · 12,15 %) |

**Comparaison des taux par motif**

Les taux sont rapportés aux lignes négatives de chaque compagnie. L’écart est calculé avant arrondi.

| Motif | Minimum (%) | Compagnie au minimum | Maximum (%) | Compagnie au maximum | Écart (points) |
| --- | ---: | --- | ---: | --- | ---: |
| Late Flight | 9,39 | Virgin America | 28,17 | Delta | 18,78 |
| Customer Service Issue | 20,84 | Delta | 39,18 | American | 18,35 |
| Flight Booking Problems | 4,61 | Delta | 15,47 | Virgin America | 10,86 |
| Can't Tell | 10,10 | American | 19,48 | Delta | 9,37 |
| Cancelled Flight | 5,34 | Delta | 13,66 | Southwest | 8,32 |
| Lost Luggage | 2,76 | Virgin America | 10,22 | United | 7,45 |
| Bad Flight | 4,44 | American | 10,50 | Virgin America | 6,06 |
| Flight Attendant Complaints | 2,76 | Virgin America | 6,38 | United | 3,62 |
| Damaged Luggage | 0,49 | US Airways | 2,21 | Virgin America | 1,72 |
| longlines | 1,47 | Delta | 2,45 | Southwest | 0,98 |

**Catégorie `Can't Tell`**

Cette catégorie d’annotation représente **1 190 lignes (12,97 %)**. Elle mesure la part des lignes pour lesquelles aucun motif précis n’a été attribué.

| Compagnie | Lignes négatives | Motif indéterminé | Part (%) |
| --- | ---: | ---: | ---: |
| Delta | 955 | 186 | 19,48 |
| United | 2 633 | 379 | 14,39 |
| Southwest | 1 186 | 159 | 13,41 |
| Virgin America | 181 | 22 | 12,15 |
| US Airways | 2 263 | 246 | 10,87 |
| American | 1 960 | 198 | 10,10 |

**Trois premiers motifs précis par compagnie**

Les parts restent rapportées à toutes les lignes négatives de la compagnie, y compris celles dont le motif est indéterminé.

| Compagnie | 1er motif | 2e motif | 3e motif |
| --- | --- | --- | --- |
| American | Customer Service Issue (768 · 39,18 %) | Late Flight (249 · 12,70 %) | Cancelled Flight (246 · 12,55 %) |
| Delta | Late Flight (269 · 28,17 %) | Customer Service Issue (199 · 20,84 %) | Bad Flight (64 · 6,70 %) |
| Southwest | Customer Service Issue (391 · 32,97 %) | Cancelled Flight (162 · 13,66 %) | Late Flight (152 · 12,82 %) |
| US Airways | Customer Service Issue (811 · 35,84 %) | Late Flight (453 · 20,02 %) | Cancelled Flight (189 · 8,35 %) |
| United | Customer Service Issue (681 · 25,86 %) | Late Flight (525 · 19,94 %) | Lost Luggage (269 · 10,22 %) |
| Virgin America | Customer Service Issue (60 · 33,15 %) | Flight Booking Problems (28 · 15,47 %) | Bad Flight (19 · 10,50 %) |

Le notebook contient une carte thermique des pourcentages, des barres empilées à 100 % et un graphique comparatif des trois premiers motifs par compagnie.

**Conclusion scientifique**

Les profils des motifs annotés diffèrent entre compagnies parmi les lignes négatives. `Customer Service Issue` arrive en tête dans cinq compagnies sur six. Chez Delta, `Late Flight` occupe le premier rang (269 sur 955, soit 28,17 %). Ce motif présente l’écart le plus marqué entre compagnies (18,78 points), suivi de `Customer Service Issue` (18,35 points). Ces taux sont conditionnels au sentiment négatif. Ils décrivent la composition des annotations dans le corpus. Une comparaison du risque réel de retard ou de problème de service nécessiterait des données rapportées au trafic et des conditions de collecte comparables.

La catégorie `Can't Tell` concerne 1 190 lignes négatives (12,97 %), avec des taux allant de 10,10 % chez American à 19,48 % chez Delta. Elle décrit l’absence de motif précis dans l’annotation. Sa fréquence peut refléter le contenu des tweets, le contexte accessible et les choix d’annotation. Elle entre dans les trois premières catégories de cinq compagnies, ce qui change le troisième rang lorsqu’on examine uniquement les motifs précis.

**Recommandations**

- Accompagner les parts de leurs effectifs et rappeler qu’elles utilisent les lignes négatives de chaque compagnie. Accorder une attention particulière aux comparaisons fondées sur les 181 lignes négatives de Virgin America.
- Présenter séparément le taux de `Can't Tell` et examiner des exemples par compagnie avec les consignes et le contexte disponibles. Signaler explicitement tout changement de dénominateur dans une analyse limitée aux motifs précis.
- Utiliser les motifs dominants pour orienter l’audit des annotations, puis vérifier les écarts sur des données comparables en période et en couverture. Réserver les motifs à l’analyse descriptive et à l’audit des annotations.

### 2.6.3 — Analyse temporelle des sentiments

Les dates de `tweet_created` sont converties dans une série temporaire en UTC en tenant compte des décalages du CSV. Les volumes utilisent les horodatages convertis. Les proportions quotidiennes utilisent les lignes du jour dont le sentiment est dans les trois classes attendues. La distribution horaire utilise l’ensemble des horodatages convertis.

Le premier et le dernier jour UTC sont signalés comme potentiellement incomplets. Les bornes des tweets observés ne renseignent pas sur le début ou la fin effective de la collecte. Une journée compte comme faible volume sous 100 lignes avec sentiment valide. À ce niveau, une seule ligne représente plus d’un point de pourcentage du dénominateur. Une journée sans observation a un effectif de zéro et un taux non défini. Les zones grisées et les astérisques indiquent les jours signalés.

**Période et contrôle des dates**

Les **14 640** horodatages ont été convertis en UTC. Le contrôle relève **0** valeur manquante et **0** erreur de conversion. Le premier tweet est daté du **17 février 2015 à 07:36:05 UTC**, le dernier du **24 février 2015 à 19:53:37 UTC**. Les huit dates du calendrier UTC contiennent au moins une observation.

**Volumes et sentiments par jour UTC**

| Jour UTC | Tweets horodatés | Sentiments valides | Negative | Neutral | Positive | Signalement |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 2015-02-17 | 953 | 953 | 552 (57,92 %) | 220 (23,08 %) | 181 (18,99 %) | Bord de période |
| 2015-02-18 | 1 416 | 1 416 | 827 (58,40 %) | 304 (21,47 %) | 285 (20,13 %) | — |
| 2015-02-19 | 1 298 | 1 298 | 666 (51,31 %) | 346 (26,66 %) | 286 (22,03 %) | — |
| 2015-02-20 | 1 512 | 1 512 | 849 (56,15 %) | 383 (25,33 %) | 280 (18,52 %) | — |
| 2015-02-21 | 1 418 | 1 418 | 901 (63,54 %) | 272 (19,18 %) | 245 (17,28 %) | — |
| 2015-02-22 | 2 392 | 2 392 | 1 744 (72,91 %) | 367 (15,34 %) | 281 (11,75 %) | — |
| 2015-02-23 | 3 515 | 3 515 | 2 346 (66,74 %) | 711 (20,23 %) | 458 (13,03 %) | — |
| 2015-02-24 | 2 136 | 2 136 | 1 293 (60,53 %) | 496 (23,22 %) | 347 (16,25 %) | Bord de période |

Le 17 et le 24 février sont signalés comme potentiellement incomplets. Aucune journée ne compte moins de 100 sentiments valides. La somme des volumes quotidiens est de **14 640** et égale le total des sentiments valides. Avant arrondi, les trois parts totalisent 100 % chaque jour.

Le volume maximal est observé le **23 février** avec **3 515 tweets**, dont **66,74 %** négatifs. Le taux négatif maximal est observé le **22 février** avec **72,91 %** sur **2 392 tweets**. Le notebook présente côte à côte le taux négatif journalier et sa relation graphique avec le volume du jour.

**Distribution horaire UTC**

Les parts horaires utilisent les **14 640 horodatages**. L’heure désigne le début du créneau. Tous jours confondus, le maximum est à **17 h UTC** (1 013 tweets, 6,92 %) et le minimum à **9 h UTC** (111 tweets, 0,76 %).

| Heure UTC | Effectif | Part (%) | Heure UTC | Effectif | Part (%) |
| --- | ---: | ---: | --- | ---: | ---: |
| 00:00 | 734 | 5,01 | 12:00 | 368 | 2,51 |
| 01:00 | 754 | 5,15 | 13:00 | 477 | 3,26 |
| 02:00 | 751 | 5,13 | 14:00 | 621 | 4,24 |
| 03:00 | 675 | 4,61 | 15:00 | 776 | 5,30 |
| 04:00 | 602 | 4,11 | 16:00 | 926 | 6,33 |
| 05:00 | 430 | 2,94 | 17:00 | 1 013 | 6,92 |
| 06:00 | 292 | 1,99 | 18:00 | 962 | 6,57 |
| 07:00 | 193 | 1,32 | 19:00 | 986 | 6,73 |
| 08:00 | 131 | 0,89 | 20:00 | 824 | 5,63 |
| 09:00 | 111 | 0,76 | 21:00 | 900 | 6,15 |
| 10:00 | 174 | 1,19 | 22:00 | 927 | 6,33 |
| 11:00 | 225 | 1,54 | 23:00 | 788 | 5,38 |

Le notebook contient la courbe du volume quotidien, les courbes des effectifs et des proportions des trois sentiments, la courbe du taux négatif avec son graphique de comparaison au volume, les barres horaires et la carte thermique jour–heure.


**Conclusion scientifique — analyse temporelle**

Le maximum de volume (3 515 lignes le 23 février 2015 UTC) ne coïncide pas avec le maximum du taux négatif (72,91 % sur 2 392 lignes le 22 février). Le minimum du taux négatif est de 51,31 % le 19 février. Les jours aux bornes peuvent être incomplets. La fenêtre de huit jours, le mode de collecte et l'utilisation de l'UTC ne permettent pas d'établir une saisonnalité, d'attribuer les variations à un événement externe ni d'inférer les habitudes horaires locales des passagers.

**Recommandations :** conserver les effectifs, dénominateurs et fuseau ; évaluer la généralisation sur des périodes nouvelles si nécessaire, sans séparer les groupes reliés par texte exact ou identifiant.

### 2.6.4 — Analyse lexicale par sentiment

Protocole implémenté dans la tâche de clôture du notebook : analyse des unigrammes et bigrammes en anglais, masquage temporaire des mentions, URL et variantes explicites de noms de compagnies, normalisation de la casse, conservation des négations et des apostrophes. Les hashtags sont analysés comme mots. Les fréquences documentaires comptent un terme au plus une fois par ligne ; les bigrammes ne traversent pas les limites des segments. La comparaison utilise les pourcentages par sentiment et leur différence en points avec les autres sentiments. Le classement différentiel impose un support global d'au moins 20 lignes. Les résultats sont descriptifs et ne servent pas à sélectionner des variables à partir du futur jeu de test.

Les tableaux et graphiques ont été exécutés dans le notebook local. Une vérification indépendante a été effectuée sur une copie publique du CSV (voir la note de validation 2.7). La réimplémentation du protocole de tokenisation et de fréquence documentaire fournit les résultats agrégés suivants. Chaque terme est compté une seule fois par ligne ; les deux pourcentages utilisent respectivement les lignes du sentiment et toutes les autres lignes. Les termes sont classés par différence de prévalence, avec au moins 20 lignes de support global.

| Sentiment | n-gramme | Terme | Effectif classe | Support corpus | Part classe (%) | Part autres (%) | Écart (points) |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| negative | 1 | flight | 2 500 | 3 395 | 27,24 | 16,39 | 10,85 |
| negative | 1 | no | 1 197 | 1 372 | 13,04 | 3,20 | 9,84 |
| negative | 1 | not | 1 265 | 1 486 | 13,78 | 4,05 | 9,74 |
| neutral | 1 | can | 400 | 1 074 | 12,91 | 5,84 | 7,07 |
| neutral | 1 | do | 272 | 871 | 8,78 | 5,19 | 3,59 |
| neutral | 1 | any | 167 | 435 | 5,39 | 2,32 | 3,07 |
| positive | 1 | thanks | 601 | 1 069 | 25,43 | 3,81 | 21,62 |
| positive | 1 | thank | 439 | 587 | 18,58 | 1,21 | 17,37 |
| positive | 1 | great | 220 | 318 | 9,31 | 0,80 | 8,51 |
| negative | 2 | on hold | 493 | 502 | 5,37 | 0,16 | 5,21 |
| negative | 2 | cancelled flightled | 439 | 499 | 4,78 | 1,10 | 3,68 |
| negative | 2 | customer service | 447 | 558 | 4,87 | 2,03 | 2,84 |
| neutral | 2 | can you | 138 | 303 | 4,45 | 1,43 | 3,02 |
| neutral | 2 | on fleek | 104 | 147 | 3,36 | 0,37 | 2,98 |
| neutral | 2 | fleet's on | 102 | 145 | 3,29 | 0,37 | 2,92 |
| positive | 2 | thank you | 417 | 552 | 17,65 | 1,10 | 16,55 |
| positive | 2 | thanks for | 218 | 394 | 9,23 | 1,43 | 7,79 |
| positive | 2 | the best | 73 | 109 | 3,09 | 0,29 | 2,80 |

Les négations (no, not), l'attente (on hold) et le service client sont surreprésentés dans les textes négatifs ; des expressions de demande apparaissent chez les neutres, tandis que les remerciements sont surreprésentés dans les positifs. Ces observations ne signifient pas que chaque occurrence détermine le sentiment. Des formulations inhabituelles telles que cancelled flightled et fleet's on peuvent signaler des artefacts ou répétitions propres au corpus ; leur origine doit être auditée avant de fixer le nettoyage. L'analyse sur toutes les lignes reste exploratoire ; les transformations et hyperparamètres du modèle seront décidés sur les données d'entraînement et de validation, sans exploitation du futur test. Les résultats ne sont pas une lecture directe des sorties locales. Aucun tweet ni identifiant individuel n'est publié.

**Recommandations :** tester les transformations et le choix des n-grammes sur l'entraînement et la validation uniquement ; préserver les négations et contrôler les effets du masquage et de la casse.

### 2.6.5 — Associations statistiques

Le V de Cramér mesure une association descriptive entre variables catégorielles. Le χ² compare les effectifs observés aux effectifs attendus sous indépendance ; V = √(χ² / [n × min(r−1,c−1)]). Il ne fournit ni direction ni causalité. Les répétitions et le mode de collecte ne justifient pas une inférence naïve par test d'indépendance.

Les quatre résultats ci-dessous ont été recalculés indépendamment à partir des tableaux d'effectifs déjà présents dans ce rapport (sections 2.4.6, 2.6.1, 2.6.2 et 2.6.3). Ils ne constituent pas une lecture directe des nouvelles sorties du notebook local.

| Association | N | χ² descriptif | V de Cramér | Cellules attendues < 5 (%) |
| --- | ---: | ---: | ---: | ---: |
| Compagnie × sentiment | 14 640 | 1 154,0284 | 0,1985 | 0,00 |
| Compagnie × motif (négatifs) | 9 178 | 520,8459 | 0,1065 | 3,33 |
| Jour UTC × sentiment | 14 640 | 277,6060 | 0,0974 | 0,00 |
| Tranche de confiance × sentiment | 14 640 | 1 161,0775 | 0,1991 | 0,00 |

La corrélation de rang de Spearman entre volume quotidien et taux négatif vaut environ 0,7381 sur huit jours seulement. Cet indicateur est descriptif ; il ne démontre pas une relation stable ni causale. Les tranches de confiance sont celles de la section 2.4.6 et sont réservées à l'audit des annotations. Le V de Cramér des tranches de longueur a également été recalculé sur la copie publique de référence : 0,2414 (χ² descriptif = 1 705,8221 ; N = 14 640 ; 0 % des cellules attendues sous 5). Les effectifs sont :

| Longueur en caractères | negative | neutral | positive |
| --- | ---: | ---: | ---: |
| ≤77 | 1 383 | 1 312 | 1 025 |
| 78–114 | 2 180 | 836 | 605 |
| 115–136 | 2 837 | 565 | 424 |
| >136 | 2 778 | 386 | 309 |

La longueur présente le V le plus élevé des cinq associations calculées, sans démontrer de causalité, de pouvoir prédictif autonome ni de relation stable hors corpus. Les découpages, le nombre de catégories et les populations différentes limitent la comparaison. La réimplémentation indépendante ne remplace pas une comparaison directe avec les sorties locales.

### 2.6.6 — Synthèse exploratoire

- Le déséquilibre des classes impose une référence majoritaire, des métriques par classe et le F1 macro.
- Les différences par compagnie et période justifient des évaluations adaptées à la généralisation visée.
- Les motifs négatifs et les scores de confiance décrivent les annotations et sont exclus des entrées du classifieur.
- Les longueurs et marqueurs linguistiques fournissent des hypothèses à tester, et non des règles de nettoyage définitives.
- Les groupes de textes et identifiants répétés doivent rester dans une seule partition ; les divergences demandent un audit et une analyse de sensibilité.

### 2.7 — Conclusion générale de la phase 02

Le corpus de 14 640 lignes et 15 variables est exploitable pour la préparation d'un classifieur multiclasse. L'entrée de référence est text et la cible airline_sentiment. Les métadonnées d'annotation sont exclues des entrées prédictives. Les décisions de préparation consistent à préserver le brut, construire les groupes connexes texte/identifiant, traiter les doublons et divergences de manière documentée, vérifier l'absence de recouvrement des partitions, puis ajuster les transformations apprises sur l'entraînement uniquement. Les modèles seront comparés à une baseline sur des partitions communes et avec des métriques multiclasse adaptées.

Limites : corpus ancien, anglophone, limité à Twitter et six compagnies, non représentatif de la satisfaction réelle des passagers. Les résultats ne démontrent pas une généralisation à d'autres secteurs, langues ou périodes.

**Validation scientifique indépendante — 13 décembre 2026**

Source externe de contrôle : copie publique du dataset CrowdFlower / Kaggle Twitter US Airline Sentiment : https://github.com/jadecebeci/Twitter-Sentiment-Analysis-on-Airlines/blob/main/Tweets.csv (blob Git f83577836b94b1f961eccc6f90c4c1b6d5c5a904). Source originale : https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment. Le CSV public a été analysé en mémoire au moyen d'une réimplémentation indépendante des calculs de la tâche phase02-cloture-v1. Le fichier local n'a pas été envoyé, modifié ou remplacé. La comparaison d'empreintes cryptographiques avec le CSV local n'a pas été effectuée : l'identité exacte des deux fichiers n'est pas attestée.

Concordances avec le rapport : 14 640 lignes et 15 variables ; effectifs des trois classes, matrice compagnie × sentiment, dix motifs négatifs, quatre tranches de confiance par sentiment, 36 doublons complets excédentaires, 13 873 retweets nuls, 14 427 textes et 14 485 identifiants distincts, 25 textes et 18 identifiants divergents, deux égalités au score maximal 1, zéro texte vide ou manquant, médianes 114 caractères et 19 mots. L'audit local confirme par ailleurs l'exécution des assertions de structure et de marges des tableaux croisés, notamment temporels.

**Concordance de la section 2.4.6 restaurée :** 13 des 14 indicateurs du tableau de comparaison concordent dans le recalcul indépendant. Le comptage des hashtags donne 2 375 lignes (16,22 %) avec la règle reconstruite dièse suivi d'au moins un caractère de mot Unicode, au lieu de 2 355 (16,09 %) dans le rapport historique. Écart : 20 lignes, soit environ 0,14 point de pourcentage. L'écart est conservé et signalé ; la définition exacte du calcul historique et l'égalité des sorties locales n'ont pas été établies. La valeur de 2 375 s'applique au protocole de reconstruction vérifié sur la copie publique. Cet écart descriptif ne change pas les décisions de préparation.

**Statut de clôture :** phase 02 clôturée pour permettre la poursuite du projet. Validation technique du notebook local confirmée par TRIGGERcmd (93 cellules, 13 nouvelles cellules de code exécutées, 0 sortie d'erreur enregistrée, sections jusqu'à 2.7). Les contrôles quantitatifs essentiels et les nouveaux résultats agrégés ont été corroborés par les effectifs du rapport et le recalcul indépendant décrit ci-dessus. Réserve de traçabilité : le détail des sorties locales et l'empreinte du CSV local ne sont pas accessibles par la passerelle actuelle ; la concordance exacte entre ces sorties et le recalcul externe n'est donc pas certifiée. Cette réserve, ainsi que l'écart de comptage des hashtags, sont documentées et ne bloquent pas la préparation des données. La phase 03 n'a pas été commencée.

**Décision de passage :** autoriser la phase 03 — Préparation des données, avec conservation des fichiers bruts et des sauvegardes, définition d'un partitionnement par groupes connexes texte/identifiant, et séparation stricte des données d'entraînement, de validation et de test.
