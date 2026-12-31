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

## Qualité des données

| Contrôle | Effectif | Pourcentage |
| --- | ---: | ---: |
| text manquant | 0 | 0,00 % |
| airline_sentiment manquant | 0 | 0,00 % |
| tweet_id manquant | 0 | 0,00 % |
| Texte vide ou composé uniquement d’espaces | 0 | 0,00 % |
| Sentiment renseigné hors des classes attendues | 0 | 0,00 % |

Sur les 14 640 tweets, les trois colonnes contrôlées sont complètes. Aucun texte n’est vide ou composé uniquement d’espaces. Tous les sentiments appartiennent aux classes `negative`, `neutral` ou `positive`.

## Doublons et annotations

Les occurrences excédentaires sont celles qui suivent la première apparition de chaque valeur ou combinaison répétée. Les observations concernées incluent aussi la première apparition. Les deux pourcentages portent sur les 14 640 lignes.

| Critère | Occurrences excédentaires | % excédentaires | Observations concernées | % concernées |
| --- | ---: | ---: | ---: | ---: |
| Ligne complète | 36 | 0,25% | 72 | 0,49% |
| tweet_id | 155 | 1,06% | 310 | 2,12% |
| text | 213 | 1,45% | 400 | 2,73% |
| text et airline_sentiment | 188 | 1,28% | 354 | 2,42% |

Sur les 187 textes répétés, 25 sont associés à plusieurs sentiments. Les 155 identifiants répétés renvoient chacun à un texte identique, mais le sentiment varie pour 18 d’entre eux. Un identifiant répété ne garantit donc pas une annotation identique.

## Qualité des textes

Les caractères incluent les espaces. Chaque suite de caractères séparée par des blancs compte pour un mot, y compris une mention ou une URL. Les pourcentages portent sur les 14 640 tweets. Chaque tweet compte une seule fois par indicateur. Les mentions et hashtags sont recherchés en dehors des liens HTTP(S) ou commençant par `www.`.

| Longueur | Minimum | Q1 (25 %) | Médiane | Q3 (75 %) | Maximum |
| --- | ---: | ---: | ---: | ---: | ---: |
| Caractères | 12 | 77 | 114 | 136 | 186 |
| Mots | 2 | 12 | 19 | 23 | 36 |

| Indicateur | Effectif | Pourcentage |
| --- | ---: | ---: |
| Deux mots au maximum | 120 | 0,82% |
| URL | 1173 | 8,01% |
| Mention | 14640 | 100,00% |
| Hashtag | 2355 | 16,09% |
| Vide après exclusion des URL et mentions | 0 | 0,00% |

La médiane est de 114 caractères et de 19 mots. Les 120 tweets courts ont tous deux mots et peuvent exprimer un sentiment, comme « @VirginAmerica Thanks! ». Tous les tweets contiennent une mention. Après exclusion temporaire des URL et des mentions, aucun texte ne se réduit à une chaîne vide ou à des espaces.

## Déséquilibre des classes

La répartition porte sur les 14 640 tweets du fichier d’origine.

| Sentiment | Effectif | Pourcentage |
| --- | ---: | ---: |
| negative | 9178 | 62,69% |
| neutral | 3099 | 21,17% |
| positive | 2363 | 16,14% |

La classe majoritaire `negative` compte 3,88 fois autant de tweets que la classe minoritaire `positive`. Prédire systématiquement `negative` donnerait 62,69 % de bonnes prédictions, sans identifier aucun tweet neutre ou positif. Le taux de réussite global doit donc être interprété avec les résultats par classe.

## Synthèse et décisions

| Constat | Risque | Décision pour la préparation |
| --- | --- | --- |
| `text`, `airline_sentiment` et `tweet_id` sont complets. Les trois classes sont valides. | Des colonnes liées à l’annotation pourraient révéler la cible. | Utiliser uniquement `text` comme entrée et `airline_sentiment` comme cible. Garder `tweet_id` pour les contrôles. |
| 36 lignes sont des répétitions exactes excédentaires. | Un même tweet peut peser plusieurs fois ou apparaître dans plusieurs jeux. | Retenir une occurrence par ligne identique et regrouper les textes identiques dans un même jeu lors du découpage. |
| Les sentiments divergent pour 25 textes et 18 identifiants répétés. | Garder arbitrairement la première annotation peut introduire des erreurs. | Examiner les conflits et documenter la règle d’arbitrage avant de fixer les étiquettes. |
| 120 tweets ont deux mots. Aucun texte ne devient vide sans URL ni mention. | Un seuil de longueur peut éliminer des messages expressifs. | Conserver les textes courts et vérifier le contenu après toute transformation. |
| `negative` représente 62,69 % des tweets et `positive` 16,14 %. | La classe minoritaire peut être sous-représentée dans certains jeux. | Viser un découpage stratifié en respectant les groupes de textes identiques, puis vérifier les proportions par jeu. |

## Préparation des données

La comparaison des 15 colonnes de `Tweets.csv` a permis de conserver une seule occurrence de chaque ligne strictement identique.

| Indicateur | Nombre de lignes |
| --- | ---: |
| Avant suppression | 14 640 |
| Après suppression | 14 604 |
| Lignes retirées | 36 |

La base de travail conserve `text` comme entrée et `airline_sentiment` comme cible. L’identifiant `tweet_id` sert uniquement aux contrôles.

### Conflits d'annotations

Sur les 14 604 observations, 25 textes strictement identiques au sein de leur groupe sont associés à plusieurs sentiments. Ils regroupent 57 lignes. Chaque identifiant correspond à un seul texte.

- 18 identifiants présentent plusieurs sentiments (36 lignes).
- 8 textes présentent des sentiments différents entre identifiants distincts (23 lignes).

Ces deux ensembles ont 2 lignes en commun. Elles appartiennent à un texte qui compte aussi une troisième ligne sous un autre identifiant. Le tableau attribue chaque texte entier à une seule catégorie.

| Type de conflit | Textes | Identifiants distincts | Lignes |
| --- | ---: | ---: | ---: |
| Même identifiant uniquement | 17 | 17 | 34 |
| Identifiants différents uniquement | 7 | 20 | 20 |
| Les deux types | 1 | 2 | 3 |
| **Total sans double compte** | **25** | **39** | **57** |

Aucune observation n’a été supprimée ou corrigée lors de ce contrôle.

### Confiance des annotations

Les 57 annotations des 25 textes conflictuels ont toutes un score de confiance compris entre 0 et 1 inclus. Aucun score ne manque. La correspondance a été vérifiée à partir des index et des trois colonnes de travail après dédoublonnage sur les 15 colonnes originales.

Chaque texte oppose deux sentiments. Pour chacun, on retient le meilleur score observé. L’écart est la différence entre le plus élevé et le plus faible de ces deux scores.

| Résultat par texte | Textes | Écart minimal | Écart médian | Écart maximal |
| --- | ---: | ---: | ---: | ---: |
| Un seul sentiment au maximum | 23 | 0,0056 | 0,3251 | 0,3734 |
| Égalité entre sentiments | 2 | 0 | 0 | 0 |

Aucun seuil de confiance n’a été appliqué. Toutes les annotations restent inchangées.

### Impact des conflits d'annotations

L’exclusion simulée des 57 lignes associées aux 25 textes conflictuels laisse 14 547 observations sur 14 604. La base de travail reste intacte.

| Sentiment | Effectif avant | Effectif après | Lignes écartées | Avant (%) | Après (%) | Variation (points de pourcentage) | Part retirée de la classe (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| negative | 9 159 | 9 151 | 8 | 62,716 | 62,906 | +0,191 | 0,087 |
| neutral | 3 091 | 3 070 | 21 | 21,165 | 21,104 | −0,061 | 0,679 |
| positive | 2 354 | 2 326 | 28 | 16,119 | 15,990 | −0,129 | 1,189 |

La classe positive perdrait la plus grande proportion de ses observations (1,189 %). La part de chaque sentiment dans l’ensemble varierait de moins de 0,2 point de pourcentage. Les variations sont calculées avant arrondi.

### Mise à l'écart des conflits

Les 25 textes conflictuels ont été mis à l’écart pour éviter d’associer des sentiments contradictoires à une même entrée. Le score de confiance ne départage pas toujours les annotations et la simulation montre que la part de chaque classe varie de moins de 0,2 point.

| Ensemble | Observations |
| --- | ---: |
| Avant traitement | 14 604 |
| Isolées dans `df_conflits` | 57 |
| Retenues dans `df_prep` | 14 547 |

Les deux ensembles sont disjoints et permettent de reconstituer toutes les lignes initiales avec leurs index et identifiants. Dans `df_prep`, chaque texte correspond à un seul sentiment. Les répétitions sans conflit sont conservées.

### Répétitions textuelles sans conflit

Les 14 547 observations de `df_prep` contiennent 14 402 textes distincts. Parmi eux, 126 apparaissent plusieurs fois (0,87 %), avec un maximum de 5 apparitions. Ces groupes réunissent 271 lignes (1,86 % des observations), dont 145 occurrences au-delà de la première. Toutes sont conservées.

| Sentiment | Textes répétés | Part des textes répétés | Lignes concernées | Part des lignes de la classe | Occurrences excédentaires |
| --- | ---: | ---: | ---: | ---: | ---: |
| negative | 72 | 57,14 % | 144 | 1,57 % | 72 |
| neutral | 21 | 16,67 % | 45 | 1,47 % | 24 |
| positive | 33 | 26,19 % | 82 | 3,53 % | 49 |

La classe négative compte le plus de textes répétés. La classe positive présente la plus forte proportion de lignes concernées.

| Identifiants au sein du groupe | Textes répétés | Part des textes répétés | Lignes concernées | Occurrences excédentaires |
| --- | ---: | ---: | ---: | ---: |
| Même identifiant | 99 | 78,57 % | 198 | 99 |
| Tous distincts | 25 | 19,84 % | 64 | 39 |
| Mixtes | 2 | 1,59 % | 9 | 7 |

Les groupes mixtes contiennent plusieurs identifiants dont au moins un se répète. Ils sont comptés séparément pour éviter tout double compte.

### Traitement des répétitions

Chaque identifiant correspond à un seul texte et à un seul sentiment. Pour éviter de compter plusieurs fois le même tweet, la première apparition de chaque identifiant est conservée avec son index original. Les textes identiques portant des identifiants différents restent dans la base.

| Indicateur | Avant | Après |
| --- | ---: | ---: |
| Observations | 14 547 | 14 446 |
| Identifiants distincts | 14 446 | 14 446 |
| Textes distincts | 14 402 | 14 402 |
| Identifiants répétés | 101 | 0 |
| Textes en conflit | 0 | 0 |

| Sentiment | Effectif avant | Effectif après | Part avant | Part après |
| --- | ---: | ---: | ---: | ---: |
| negative | 9 151 | 9 081 | 62,91 % | 62,86 % |
| neutral | 3 070 | 3 053 | 21,10 % | 21,13 % |
| positive | 2 326 | 2 312 | 15,99 % | 16,00 % |

Le premier passage retire 101 répétitions. Le second reproduit exactement les mêmes lignes dans le même ordre, avec les mêmes index.

### Normalisation des textes

La colonne `text_normalized` contient les textes après décodage des entités HTML et réduction des espaces. La colonne originale reste intacte. Le décodage exige un point-virgule final car, lors du contrôle initial, un second passage de `html.unescape` sans cette précaution transformait une négation en symbole.

| Indicateur | Résultat |
| --- | ---: |
| Textes analysés | 14 446 |
| Textes modifiés | 2 355 (16,30 %) |
| Textes avec entités HTML | 714 |
| Textes avec espaces superflus | 1 716 |
| Textes devenus vides | 0 |
| Textes distincts avant | 14 402 |
| Textes distincts après | 14 399 |
| Nouveaux textes en conflit | 1 |

Deux lignes portant des sentiments différents ont désormais le même texte normalisé. Les deux annotations sont conservées.

Un test sur une entité HTML doublement encodée a révélé qu’un seul décodage ne suffisait pas. La fonction décode désormais les entités complètes reconnues jusqu’à stabilisation. Le recalcul depuis les originaux et le second passage sur les textes normalisés reproduisent exactement le même résultat sur les 14 446 observations.

### Analyse du conflit après normalisation

Un seul texte normalisé regroupe deux observations de sentiments différents. La réduction d’un double espace à un espace dans l’observation positive rend les deux textes identiques. Le décodage HTML ne modifie aucun des deux textes.

| Sentiment | Observations | Score de confiance |
| --- | ---: | ---: |
| neutral | 1 | 0,6821 |
| positive | 1 | 0,7030 |

Les index conservés ont permis de retrouver les scores dans les données originales. Pour chaque ligne, l’identifiant, le texte et le sentiment correspondent à la source. Les deux observations et leurs annotations sont conservées.

### Mise à l’écart des conflits après normalisation

Les deux observations du seul texte en conflit sont conservées dans `df_conflits_normalisation`. Les trois classes restent représentées dans `df_prep`.

| Indicateur | Avant | Après | À part |
| --- | ---: | ---: | ---: |
| Observations | 14 446 | 14 444 | 2 |
| Textes normalisés distincts | 14 399 | 14 398 | 1 |
| Textes en conflit | 1 | 0 | 1 |
| Classes | 3 | 3 | 2 |

Les deux ensembles ne partagent aucun index ni aucun texte normalisé. Une fois réunis dans l’ordre initial, ils reproduisent exactement les 14 446 observations, avec leurs index, leurs colonnes et leurs annotations.

### Analyse des URL et des mentions

Chaque pourcentage est calculé sur les tweets de la ligne. Les colonnes « Mention » et « URL » incluent les tweets contenant les deux. La détection couvre les liens commençant par `http://`, `https://` ou `www.` et ignore les signes `@` internes aux liens.

| Sentiment | Tweets | Mention | URL | Les deux | Aucun |
| --- | ---: | ---: | ---: | ---: | ---: |
| negative | 9 081 | 9 081 (100 %) | 444 (4,89 %) | 444 (4,89 %) | 0 (0 %) |
| neutral | 3 052 | 3 052 (100 %) | 492 (16,12 %) | 492 (16,12 %) | 0 (0 %) |
| positive | 2 311 | 2 311 (100 %) | 226 (9,78 %) | 226 (9,78 %) | 0 (0 %) |
| Ensemble | 14 444 | 14 444 (100 %) | 1 162 (8,04 %) | 1 162 (8,04 %) | 0 (0 %) |

La suppression simulée des URL et des mentions ne rend aucun texte vide. Le nombre de textes distincts passe de 14 398 à 14 281. Parmi les textes non vides, 13 regroupent désormais plusieurs sentiments distincts, soit 44 observations concernées.

La simulation a été effectuée sur une série temporaire. La comparaison avec une copie initiale confirme que `df_prep` est inchangé.

### Comparaison des stratégies de traitement

La simulation reprend les mêmes règles de détection. Le remplacement substitue d’abord `URL` aux liens, puis `MENTION` aux mentions, et uniformise les espaces.

| Indicateur | Conservation | Suppression | Remplacement |
| --- | ---: | ---: | ---: |
| Observations | 14 444 | 14 444 | 14 444 |
| Textes distincts | 14 398 | 14 281 | 14 290 |
| Textes vides | 0 | 0 | 0 |
| Textes composés uniquement de marqueurs | 0 | 0 | 0 |
| Textes non vides en conflit | 0 | 13 | 12 |
| Observations en conflit | 0 | 44 | 41 |
| Part des observations en conflit | 0,00 % | 0,30 % | 0,28 % |

Les pourcentages portent sur les 14 444 observations. Les trois stratégies ont été comparées sans modifier les données de travail.

### Création des variantes textuelles

Un fragment accolé à une URL (`https://abc.com#section`) est désormais traité avec le lien. Un hashtag séparé par une espace reste intact. La comparaison avant et après correction sur les 14 444 textes ne révèle aucune différence pour la suppression ou le remplacement. Les résultats du tableau restent inchangés.

Les trois variantes reproduisent exactement les simulations du tableau précédent, ligne par ligne et lors d’une seconde application à la même source. Sur 14 444 observations, la conservation, la suppression et le remplacement donnent respectivement 14 398, 14 281 et 14 290 textes distincts, dont 0, 13 et 12 en conflit. Aucun texte vide ou composé uniquement de marqueurs. Les identifiants, l’index, les sentiments et les textes initiaux restent inchangés.

Nous conservons les trois variantes pour comparer leurs performances lors de la modélisation. Les colonnes `text_removed` et `text_replaced` dérivent indépendamment de `text_normalized`.

Pour prévenir les fuites de données, la future séparation devra regrouper dans un même ensemble les observations dont le texte est identique dans au moins une variante, y compris par transitivité. Les trois stratégies partageront ainsi la même partition.

### Analyse des hashtags

Sur 14 444 tweets normalisés, 2 349 (16,26 %) contiennent au moins un hashtag et 686 en contiennent plusieurs. Les 3 464 occurrences correspondent à 2 022 hashtags distincts après regroupement des variantes de casse. Les fragments d’URL sont exclus. Chaque répétition compte dans les fréquences.

| Sentiment | Tweets | Avec hashtag | Part dans la classe |
| --- | ---: | ---: | ---: |
| Négatif | 9 081 | 1 507 | 16,60 % |
| Neutre | 3 052 | 409 | 13,40 % |
| Positif | 2 311 | 433 | 18,74 % |

Les 15 hashtags les plus fréquents sont classés par nombre d’occurrences.

| Hashtag | Occurrences |
| --- | ---: |
| #destinationdragons | 81 |
| #fail | 68 |
| #jetblue | 48 |
| #unitedairlines | 45 |
| #customerservice | 36 |
| #usairways | 29 |
| #neveragain | 27 |
| #americanairlines | 26 |
| #united | 26 |
| #usairwaysfail | 26 |
| #disappointed | 25 |
| #travel | 22 |
| #help | 21 |
| #avgeek | 21 |
| #badservice | 20 |

| Indicateur | Conservation | Suppression complète | Retrait du symbole # |
| --- | ---: | ---: | ---: |
| Textes distincts | 14 398 | 14 396 | 14 398 |
| Textes vides | 0 | 0 | 0 |
| Sans contenu résiduel | 0 | 0 | 0 |
| Textes en conflit | 0 | 0 | 0 |
| Observations conflictuelles | 0 | 0 | 0 |

Le contrôle du contenu résiduel exclut temporairement les URL, les mentions et les hashtags encore présents dans chaque variante. Après retrait du seul symbole, le mot reste du contenu. Un emoji ou un signe de ponctuation suffit à rendre le résidu non vide.

La suppression complète réduit de deux le nombre de textes distincts. Aucune simulation ne crée de conflit d’annotations. Les trois stratégies restent exploratoires et les colonnes de travail sont inchangées.

### Structure des hashtags

Après exclusion des URL et de leurs fragments, les pourcentages portent sur 3 464 occurrences, répétitions comprises, ou sur 2 196 graphies distinctes, casse préservée. Le regroupement des variantes de casse ramène ce second total à 2 022 dans l’analyse précédente.

| Catégorie exclusive | Occurrences | Part | Graphies distinctes | Part |
| --- | ---: | ---: | ---: | ---: |
| Minuscules | 2 040 | 58,89 % | 1 254 | 57,10 % |
| Majuscules | 263 | 7,59 % | 162 | 7,38 % |
| Majuscule initiale uniquement | 283 | 8,17 % | 183 | 8,33 % |
| CamelCase possible | 659 | 19,02 % | 425 | 19,35 % |
| Autres | 219 | 6,32 % | 172 | 7,83 % |

Le classement privilégie les lettres de casse uniforme. Une majuscule initiale doit suivre immédiatement le symbole # et être suivie d’au moins une minuscule sans autre majuscule. Une transition directe de minuscule à majuscule signale un CamelCase possible. Les formes restantes, y compris celles sans lettre à casse, relèvent des autres formes.

| Propriété indépendante | Occurrences | Part | Graphies distinctes | Part |
| --- | ---: | ---: | ---: | ---: |
| Au moins un chiffre | 340 | 9,82 % | 286 | 13,02 % |
| Au moins un tiret bas | 0 | 0,00 % | 0 | 0,00 % |

Une segmentation fondée sur les majuscules pourrait concerner 425 graphies, soit 659 occurrences. La transition indique une frontière possible entre mots sans la garantir. Les graphies entièrement minuscules peuvent également réunir plusieurs mots.

### Simulation de la segmentation des hashtags

Les hashtags comportant une transition minuscule–majuscule apparaissent dans 580 tweets, soit 4,02 % des 14 444 tweets et 24,69 % des 2 349 tweets avec hashtags. Les 659 occurrences segmentées correspondent exactement aux 659 occurrences détectées précédemment. Une occurrence compte une seule fois, même si plusieurs espaces sont insérés.

| Indicateur | Conservation | Retrait du # | Retrait du # et segmentation |
| --- | ---: | ---: | ---: |
| Textes distincts | 14 398 | 14 398 | 14 398 |
| Textes vides | 0 | 0 | 0 |
| Nouveaux conflits d’annotations | 0 | 0 | 0 |
| Observations conflictuelles | 0 | 0 | 0 |

La simulation conserve la casse et exclut les URL et leurs fragments. Elle insère un espace uniquement entre une minuscule et une majuscule à l’intérieur des hashtags. Cette règle peut scinder un nom propre ou manquer une frontière entre deux majuscules, notamment après un sigle. Les mots accolés en minuscules restent groupés. L’absence de nouveaux conflits ne garantit donc pas la qualité linguistique des coupures.

### Validation de `segmenter_hashtags()`

Sur les 14 444 tweets, la fonction reproduit la simulation ligne par ligne pour les trois variantes. Le notebook conserve les colonnes d’origine et place les résultats dans un tableau séparé.

| Variante | Tweets modifiés | Textes distincts avant | Textes distincts après | Écarts avec la simulation |
| --- | ---: | ---: | ---: | ---: |
| `text_normalized` | 2 349 | 14 398 | 14 398 | 0 |
| `text_removed` | 2 349 | 14 281 | 14 280 | 0 |
| `text_replaced` | 2 349 | 14 290 | 14 289 | 0 |

Sur `text_normalized`, le retrait du # modifie 2 349 tweets. Parmi eux, 580 contiennent les 659 occurrences où la fonction insère au moins un espace. Les tweets et les occurrences correspondent exactement à ceux repérés lors de la simulation.

Dans chacune des deux autres variantes, deux textes auparavant distincts deviennent identiques sans réunir de sentiments divergents. Sur les trois variantes, une nouvelle exécution sur les entrées reproduit les mêmes résultats et un second passage sur les sorties les laisse inchangées.

### Analyse de la casse

Les trois variantes proviennent de la segmentation des hashtags. Une conversion préalable en minuscules aurait effacé les transitions utilisées pour séparer les mots.

#### Majuscules dans la variante normalisée et segmentée

Après exclusion des liens, des mentions et des marqueurs techniques `URL` et `MENTION`, les 14 444 tweets contiennent tous au moins deux lettres ayant une casse. Le premier taux mesure la présence d’un mot entièrement en majuscules d’au moins deux lettres parmi les tweets du sentiment indiqué. Le second mesure la part des tweets entièrement en majuscules parmi les tweets admissibles du même groupe.

| Sentiment | Tweets | Avec un mot en majuscules | Admissibles | Entièrement en majuscules |
| --- | ---: | ---: | ---: | ---: |
| Négatif | 9 081 | 2 365 (26,04 %) | 9 081 | 19 (0,21 %) |
| Neutre | 3 052 | 898 (29,42 %) | 3 052 | 15 (0,49 %) |
| Positif | 2 311 | 596 (25,79 %) | 2 311 | 24 (1,04 %) |
| Ensemble | 14 444 | 3 859 (26,72 %) | 14 444 | 58 (0,40 %) |

Les 15 mots les plus fréquents parmi les 6 360 occurrences en majuscules sont présentés ci-dessous. Les pourcentages portent sur les occurrences, répétitions comprises.

| Mot | Occurrences | Part |
| --- | ---: | ---: |
| DM | 241 | 3,79 % |
| AA | 191 | 3,00 % |
| JFK | 172 | 2,70 % |
| US | 144 | 2,26 % |
| DFW | 132 | 2,08 % |
| LAX | 127 | 2,00 % |
| SFO | 110 | 1,73 % |
| ORD | 109 | 1,71 % |
| PHL | 104 | 1,64 % |
| DCA | 98 | 1,54 % |
| RT | 94 | 1,48 % |
| CLT | 84 | 1,32 % |
| BOS | 83 | 1,31 % |
| EWR | 83 | 1,31 % |
| NYC | 69 | 1,08 % |

La présence de sigles et de codes d’aéroports limite l’interprétation des majuscules comme signe d’insistance. Les tweets entièrement en majuscules sont rares, même dans la classe positive où leur proportion est la plus élevée.

#### Simulation de la conversion en minuscules

Les séries temporaires conservent les liens avec leurs fragments, les mentions et les marqueurs techniques. Chaque élément protégé compte pour un jeton. Ailleurs, la même règle sensible à la casse extrait les suites de lettres, chiffres et traits de soulignement avant et après conversion. La réduction correspond au nombre de jetons distincts perdus divisé par la taille initiale du vocabulaire.

Chaque variante conserve ses 14 444 observations et ne compte aucun texte vide avant ou après conversion. Les flèches indiquent le passage de la variante segmentée à sa simulation.

| Variante | Textes modifiés | Vocabulaire | Réduction | Textes distincts |
| --- | ---: | ---: | ---: | ---: |
| `text_normalized` | 12 402 | 17 958 → 15 001 | 16,47 % | 14 398 → 14 387 |
| `text_removed` | 12 402 | 15 873 → 12 916 | 18,63 % | 14 280 → 14 261 |
| `text_replaced` | 12 402 | 15 876 → 12 919 | 18,63 % | 14 289 → 14 270 |

Un conflit correspond à un texte associé à plusieurs sentiments. Pour chaque variante, un groupe final conflictuel est nouveau si aucun de ses textes sources ne présentait déjà de conflit.

| Variante | Conflits avant → après | Nouveaux conflits | Observations de ces nouveaux conflits | Observations devenues conflictuelles au total |
| --- | ---: | ---: | ---: | ---: |
| `text_normalized` | 0 → 2 | 2 | 4 | 4 |
| `text_removed` | 13 → 14 | 2 | 4 | 7 |
| `text_replaced` | 12 → 14 | 3 | 7 | 8 |

Des conflits existants peuvent fusionner. La variation nette de leur nombre sous-estime alors les nouveaux conflits. Dans `text_removed`, quatre observations forment deux nouveaux conflits et trois autres rejoignent des groupes déjà conflictuels.

La réduction du vocabulaire dépend de la tokenisation retenue. Elle ne permet pas de conclure à un gain de performance pour la classification. La conversion efface aussi des distinctions de sens ou d’emphase possibles.

#### Validation de la conversion en minuscules

La fonction facultative `convertir_minuscules()` reproduit la simulation ligne par ligne après la segmentation des hashtags. Sur chacune des trois variantes, elle modifie 12 402 des 14 444 textes sans produire de texte vide.

| Variante | Vocabulaire après conversion | Textes distincts | Conflits d’annotations | Écarts avec la simulation |
| --- | ---: | ---: | ---: | ---: |
| `text_normalized` | 15 001 | 14 387 | 2 | 0 |
| `text_removed` | 12 916 | 14 261 | 14 | 0 |
| `text_replaced` | 12 919 | 14 270 | 14 | 0 |

Les URL et leurs fragments, les mentions et les marqueurs techniques restent identiques. Des tests complémentaires vérifient la conservation des valeurs manquantes et des séparateurs. Sur les trois variantes, une nouvelle exécution reproduit les résultats et un second passage sur les sorties ne les modifie plus. Les séries segmentées et toutes les colonnes de `df_prep` restent intactes.

### Analyse de la ponctuation

#### Fréquences par sentiment

Sur les textes normalisés après segmentation des hashtags, chaque tweet compte au plus une fois par indicateur. Les URL, leurs fragments, les mentions et les marqueurs techniques sont exclus des mesures. Les pourcentages utilisent l’effectif de chaque colonne. Les indicateurs se recoupent, par exemple `!!` compte aussi pour `!`.

| Indicateur | Ensemble (14 444) | Négatif (9 081) | Neutre (3 052) | Positif (2 311) |
| --- | ---: | ---: | ---: | ---: |
| Exclamation | 3 180 (22,02 %) | 1 549 (17,06 %) | 442 (14,48 %) | 1 189 (51,45 %) |
| Interrogation | 3 638 (25,19 %) | 2 354 (25,92 %) | 1 183 (38,76 %) | 101 (4,37 %) |
| Suspension (au moins trois points ou …) | 954 (6,60 %) | 679 (7,48 %) | 169 (5,54 %) | 106 (4,59 %) |
| Exclamation répétée | 597 (4,13 %) | 327 (3,60 %) | 69 (2,26 %) | 201 (8,70 %) |
| Interrogation répétée | 280 (1,94 %) | 221 (2,43 %) | 54 (1,77 %) | 5 (0,22 %) |
| Combinaison !? ou ?! | 207 (1,43 %) | 166 (1,83 %) | 34 (1,11 %) | 7 (0,30 %) |
| Apostrophe entre lettres | 4 524 (31,32 %) | 3 290 (36,23 %) | 764 (25,03 %) | 470 (20,34 %) |

Les exclamations apparaissent dans plus de la moitié des tweets positifs. Les interrogations sont proportionnellement plus fréquentes dans la classe neutre, même si la classe négative en compte davantage en valeur absolue. Ces associations ne suffisent pas à prédire le sentiment d’un tweet.

#### Simulation à casse constante

Chaque stratégie conserve les 14 444 observations de chaque variante segmentée et ne produit aucun texte vide. Les liens, mentions et marqueurs restent intacts. La suppression générale remplace les caractères de ponctuation Unicode par des espaces pour éviter de fusionner les mots. Le traitement sélectif préserve en plus les signes expressifs étudiés, les apostrophes internes, les émoticônes reconnues et les séquences emoji protégées.

| Variante | Stratégie | Modifiés | Distincts avant → après | Vocabulaire | Nouveaux conflits | Observations concernées |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `text_normalized` | Conservation | 0 | 14 398 → 14 398 | 18 372 | 0 | 0 |
| `text_normalized` | Suppression générale | 13 305 | 14 398 → 14 360 | 18 091 | 7 | 26 |
| `text_normalized` | Sélectif | 10 728 | 14 398 → 14 389 | 18 353 | 0 | 0 |
| `text_removed` | Conservation | 0 | 14 280 → 14 280 | 16 287 | 0 | 0 |
| `text_removed` | Suppression générale | 13 305 | 14 280 → 14 224 | 16 006 | 7 | 24 |
| `text_removed` | Sélectif | 10 728 | 14 280 → 14 261 | 16 268 | 0 | 0 |
| `text_replaced` | Conservation | 0 | 14 289 → 14 289 | 16 290 | 0 | 0 |
| `text_replaced` | Suppression générale | 13 305 | 14 289 → 14 237 | 16 009 | 7 | 23 |
| `text_replaced` | Sélectif | 10 728 | 14 289 → 14 273 | 16 271 | 0 | 0 |

Un nouveau conflit réunit plusieurs sentiments sans provenir d’un groupe déjà conflictuel dans la variante de départ. La dernière colonne compte toutes les observations de ces nouveaux groupes. La suppression générale crée sept nouveaux conflits par variante. Le traitement sélectif réduit aussi le nombre de textes distincts, sans créer de nouveau conflit selon ce critère.

#### Limites de la simulation

Le vocabulaire compte les formes distinctes en respectant la casse. Chaque élément technique et chaque mot à apostrophe interne forment un jeton. Les autres signes non blancs sont comptés séparément. Cette règle diffère de celle de l’analyse de la casse. Les symboles hors catégorie Unicode de ponctuation subsistent même après suppression générale.

La suppression générale scinde des contractions comme `You're` en `You re`. Repérer les apostrophes droites ou courbes entre lettres permet de préserver ces formes, mais omet les possessifs à apostrophe finale. Les motifs d’émoticônes ne couvrent pas toutes les graphies possibles. L’absence de nouveaux conflits ne garantit ni la conservation du sens ni un gain de performance. Les trois stratégies restent expérimentales.

### Analyse des emojis et émoticônes

#### Répartition par sentiment

Sur les 14 444 textes normalisés après segmentation des hashtags, avant conversion en minuscules ou retrait de ponctuation, 849 tweets (5,88 %) contiennent au moins un emoji ou une émoticône. Les deux premières lignes incluent les 17 tweets mixtes. Chaque pourcentage utilise l’effectif de sa colonne.

| Indicateur | Ensemble (14 444) | Négatif (9 081) | Neutre (3 052) | Positif (2 311) |
| --- | ---: | ---: | ---: | ---: |
| Avec emoji | 488 (3,38 %) | 174 (1,92 %) | 127 (4,16 %) | 187 (8,09 %) |
| Avec émoticône | 378 (2,62 %) | 127 (1,40 %) | 69 (2,26 %) | 182 (7,88 %) |
| Les deux | 17 (0,12 %) | 3 (0,03 %) | 1 (0,03 %) | 13 (0,56 %) |
| Aucun | 13 595 (94,12 %) | 8 783 (96,72 %) | 2 857 (93,61 %) | 1 955 (84,60 %) |
| Uniquement ces signes | 0 (0 %) | 0 (0 %) | 0 (0 %) | 0 (0 %) |

Les deux familles sont proportionnellement plus présentes dans les tweets positifs. Les effectifs mixtes sont trop faibles pour interpréter finement leurs différences par classe. Après exclusion des URL, de leurs fragments et des mentions, aucun tweet ne se compose exclusivement de signes reconnus et d’espaces. Ce critère strict exclut aussi les textes contenant un autre signe de ponctuation.

#### Graphies les plus fréquentes

La détection recense 987 occurrences d’emojis pour 123 graphies distinctes et 391 occurrences d’émoticônes pour 25 graphies. Les répétitions comptent ici. À fréquence égale, l’ordre de première apparition départage les formes.

| Emoji | Occurrences | Émoticône | Occurrences |
| --- | ---: | --- | ---: |
| 🙏 | 125 | `:)` | 151 |
| 😂 | 62 | `:(` | 89 |
| ✈️ | 49 | `;)` | 42 |
| 😭 | 44 | `:-)` | 27 |
| 👍 | 42 | `:/` | 18 |
| 😡 | 33 | `<3` | 15 |
| 😢 | 32 | `;-)` | 9 |
| 😊 | 31 | `:-(` | 9 |
| 👏 | 28 | `:D` | 8 |
| ❤️ | 24 | `:-/` | 5 |
| 😉 | 20 | `:))` | 2 |
| ✌️ | 19 | `:\|` | 2 |
| 😩 | 18 | `:P` | 2 |
| 😁 | 17 | `:-D` | 1 |
| 😒 | 17 | `;p` | 1 |

#### Simulation et limites

| Stratégie | Modifiés | Distincts | Vides | Vocabulaire | Nouveaux conflits | Observations conflictuelles |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservation | 0 | 14 398 | 0 | 18 148 | 0 | 0 |
| Suppression | 849 | 14 392 | 0 | 18 000 | 1 | 2 |
| Description anglaise | 849 | 14 397 | 0 | 18 130 | 0 | 0 |

Les trois stratégies conservent les 14 444 observations. Chaque URL, mention, emoji ou émoticône reconnu forme un jeton. Le reste est découpé en suites de caractères de mot et en signes non blancs isolés, sans changer la casse. Les marqueurs descriptifs utilisent des traits de soulignement pour rester des jetons entiers.

Les liens et mentions sont isolés avant la détection pour éviter les faux positifs dans les protocoles et fragments. La bibliothèque `emoji` 2.16.0 repère les séquences Unicode et fournit leurs descriptions anglaises. Certaines graphies reconnues ont aussi un usage typographique. Les expressions régulières décrivent un répertoire limité d’émoticônes et peuvent confondre ponctuation et visages.

La suppression rend identiques deux textes de sentiments différents. La description regroupe certaines graphies sans créer de conflit dans cet échantillon. Les marqueurs décrivent la forme sans attribuer de sentiment. Ils ne restituent pas nécessairement l’intention ou l’ironie et leur effet sur la classification reste à mesurer.

### Analyse des négations

#### Présence par sentiment

Sur 14 444 tweets normalisés après segmentation des hashtags, 4 756 contiennent au moins une négation détectée (32,93 %), pour 5 754 occurrences. Les apostrophes et la ponctuation sont conservées. Chaque pourcentage utilise l’effectif de sa colonne. Les lignes se recoupent et chaque tweet compte une fois par indicateur.

| Indicateur | Ensemble (14 444) | Négatif (9 081) | Neutre (3 052) | Positif (2 311) |
| --- | ---: | ---: | ---: | ---: |
| Au moins une négation | 4 756 (32,93 %) | 4 048 (44,58 %) | 441 (14,45 %) | 267 (11,55 %) |
| Au moins deux occurrences | 886 (6,13 %) | 814 (8,96 %) | 56 (1,83 %) | 16 (0,69 %) |
| Au moins une contraction négative | 1 934 (13,39 %) | 1 633 (17,98 %) | 188 (6,16 %) | 113 (4,89 %) |

#### Formes les plus fréquentes

La recherche porte sur des mots entiers et exclut les URL avec leurs fragments, les mentions et les marqueurs techniques. Chaque correspondance compte une seule fois. Ainsi, « cannot » ne contribue pas au total de « not ». Le classement regroupe les variantes de casse et les apostrophes droites et typographiques.

| Forme | Occurrences |
| --- | ---: |
| not | 1 575 |
| no | 1 501 |
| can't | 536 |
| don't | 461 |
| never | 330 |
| didn't | 200 |
| doesn't | 167 |
| won't | 165 |
| nothing | 158 |
| isn't | 96 |
| haven't | 95 |
| couldn't | 95 |
| wasn't | 89 |
| wouldn't | 53 |
| cannot | 51 |

#### Simulation du développement des contractions

| Stratégie | Textes modifiés | Distincts avant → après | Vocabulaire | Vides | Nouveaux conflits | Observations concernées |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Conservation | 0 | 14 398 → 14 398 | 18 372 | 0 | 0 | 0 |
| Développement | 1 933 | 14 398 → 14 398 | 18 330 | 0 | 0 | 0 |

Les deux stratégies conservent les 14 444 observations. Le même découpage sensible à la casse traite chaque élément technique et chaque mot à apostrophe interne comme un jeton. Il compte les autres signes non blancs séparément. Le développement réduit le vocabulaire de 42 formes distinctes sans créer de conflit entre annotations.

Le dictionnaire conserve les formes simples et les trois occurrences de « ain’t », dont l’auxiliaire dépend du contexte. Un seul des 1 934 tweets avec contraction ne contient aucune contraction développable, ce qui explique les 1 933 textes modifiés.

#### Limites de l’interprétation

Les négations sont plus fréquentes dans la classe négative, mais apparaissent aussi dans 267 tweets positifs. Une négation peut exprimer l’absence de problème et « not only » peut introduire une appréciation favorable. La construction « neither … nor » compte pour deux occurrences lexicales. Les graphies sans apostrophe ou absentes du dictionnaire peuvent échapper à la détection. Cette méthode ne détermine ni la portée de la négation ni le sentiment du tweet.

### Validation des traitements textuels

#### Contrôles indépendants

Chaque fonction reçoit les mêmes 14 444 textes normalisés après segmentation des hashtags, sans conversion en minuscules. Les écarts sont comptés ligne par ligne par rapport aux sorties des simulations.

| Traitement | Modifiés en simulation | Modifiés par la fonction | Sorties différentes |
| --- | ---: | ---: | ---: |
| Développement des contractions | 1 933 | 1 933 | 0 |
| Description des emojis et émoticônes | 849 | 849 | 0 |
| Ponctuation sélective | 10 728 | 10 728 | 0 |

La simulation de ponctuation protège désormais `</3` comme le faisait déjà le module. Elle modifie 10 728 textes par variante contre 10 729 auparavant. L’écart d’une ligne avec le module disparaît.

#### Essai combiné

Le développement précède le filtrage des apostrophes. La conversion des emojis et émoticônes intervient ensuite, avant le traitement sélectif de la ponctuation. Les traits de soulignement des marqueurs descriptifs restent intacts. Pour chaque variante segmentée, les flèches comparent les valeurs avant et après les trois opérations.

| Variante | Observations | Modifiés | Textes distincts | Vides | Vocabulaire |
| --- | ---: | ---: | ---: | ---: | ---: |
| `text_normalized` | 14 444 | 11 363 | 14 398 → 14 388 | 0 | 18 372 → 18 317 |
| `text_removed` | 14 444 | 11 363 | 14 280 → 14 260 | 0 | 16 287 → 16 232 |
| `text_replaced` | 14 444 | 11 363 | 14 289 → 14 272 | 0 | 16 290 → 16 235 |

Le découpage commun respecte la casse et conserve les éléments techniques, les mots à apostrophe interne et les marqueurs descriptifs comme unités. Les autres signes non blancs sont comptés séparément. Cette convention est celle de l’analyse de la ponctuation. Elle diffère du comptage des emojis composés dans leur analyse spécifique.

| Variante | Conflits avant → après | Nouveaux conflits | Observations des nouveaux conflits | Observations conflictuelles après |
| --- | ---: | ---: | ---: | ---: |
| `text_normalized` | 0 → 0 | 0 | 0 | 0 |
| `text_removed` | 13 → 13 | 0 | 0 | 52 |
| `text_replaced` | 12 → 12 | 0 | 0 | 49 |

Un conflit est nouveau si aucun texte source du groupe final ne présentait déjà plusieurs sentiments. Aucun nouveau conflit ne survient, mais les conflits antérieurs persistent. Sur le corpus testé, chaque fonction isolée et chaque essai combiné reproduisent les mêmes sorties à partir des entrées initiales. Un second passage sur les sorties ne change aucun texte. Les éléments techniques et les marqueurs descriptifs contrôlés restent intacts.

#### Distinction entre cœur et cœur brisé

La conversion associe `<3` à `emoticon_heart` et `</3` à `emoticon_broken_heart`. La barre distingue les deux formes sans présumer du sentiment. Les répétitions du chiffre 3 restent acceptées. Un autre chiffre à la suite empêche une correspondance partielle dans un nombre.

Le tableau compare les sorties combinées de l’ancien dictionnaire et du dictionnaire corrigé sur les mêmes observations. Une seule ligne par variante change de marqueur. Le nombre de textes modifiés par rapport à l’entrée segmentée reste de 11 363 sur 14 444.

| Variante | Sorties modifiées | Vocabulaire avant → après | Textes distincts inchangés | Conflits inchangés | Observations conflictuelles inchangées |
| --- | ---: | ---: | ---: | ---: | ---: |
| `text_normalized` | 1 | 18 316 → 18 317 | 14 388 | 0 | 0 |
| `text_removed` | 1 | 16 231 → 16 232 | 14 260 | 13 | 52 |
| `text_replaced` | 1 | 16 234 → 16 235 | 14 272 | 12 | 49 |

Pour la conversion descriptive seule sur la variante normalisée, le vocabulaire passe de 18 129 à 18 130 formes. Les 849 textes modifiés et les 14 397 textes distincts restent inchangés en nombre. Le développement des contractions et la ponctuation sélective préservent la distinction. Les essais répétés et le second passage sur les sorties ne montrent aucun écart.
