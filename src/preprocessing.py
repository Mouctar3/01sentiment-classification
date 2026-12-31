import html
import re
import unicodedata

import emoji
import pandas as pd


def retirer_repetitions(df: pd.DataFrame) -> pd.DataFrame:
    """Vérifie les textes et sentiments puis conserve la première ligne de chaque tweet_id."""
    colonnes = ["tweet_id", "text", "airline_sentiment"]
    absentes = [nom for nom in colonnes if nom not in df.columns]
    if absentes:
        raise ValueError(f"Colonnes manquantes : {', '.join(absentes)}")
    if df[colonnes].isna().any().any():
        raise ValueError("Identifiant, texte ou sentiment manquant.")

    # Contrôler toutes les occurrences avant de sélectionner la première.
    valeurs = df.groupby("tweet_id")[["text", "airline_sentiment"]].nunique()
    incoherences = valeurs.gt(1).sum()
    if incoherences.any():
        raise ValueError(
            f"Identifiants associés à plusieurs textes : {incoherences['text']}. "
            f"Identifiants associés à plusieurs sentiments : {incoherences['airline_sentiment']}."
        )

    return df.drop_duplicates(subset="tweet_id", keep="first").copy()


_ENTITE = re.compile(r"&(?:#[0-9]+|#[xX][0-9a-fA-F]+|[a-zA-Z][a-zA-Z0-9]*);")


def _decoder_entite(motif: re.Match) -> str:
    code = motif.group()
    # Éviter le décodage partiel des noms inconnus et des paramètres d'URL.
    if code.startswith("&#") or code[1:] in html.entities.html5:
        return html.unescape(code)
    return code


def normaliser_texte(texte):
    """Décode les entités HTML et uniformise les espaces sans altérer les valeurs manquantes."""
    if pd.isna(texte):
        return texte

    # Une entité décodée peut révéler une autre entité.
    while True:
        decode = _ENTITE.sub(_decoder_entite, texte)
        if decode == texte:
            return " ".join(decode.split())
        texte = decode


def separer_conflits(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Renvoie les observations cohérentes puis celles en conflit après normalisation."""
    if df[["text_normalized", "airline_sentiment"]].isna().any().any():
        raise ValueError("Texte normalisé ou sentiment manquant.")

    sentiments = df.groupby("text_normalized")["airline_sentiment"].nunique()
    en_conflit = df["text_normalized"].isin(sentiments.index[sentiments > 1])
    return df.loc[~en_conflit].copy(), df.loc[en_conflit].copy()


# Un # accolé au lien introduit un fragment. Un espace termine le lien
# avant un hashtag indépendant. La classe finale exclut la ponctuation usuelle.
MOTIF_URL = re.compile(
    r"(?:https?://|www\.)[a-z0-9][a-z0-9._~:/?#@!$&*+,;=%-]*[a-z0-9_~/%=-]",
    re.IGNORECASE | re.ASCII,
)
# Exclure les @ précédés d’un caractère de mot protège les adresses courantes.
# Le nom de compte accepte les lettres ASCII, les chiffres et le soulignement.
MOTIF_MENTION = re.compile(r"(?<!\w)@[A-Za-z0-9_]+")


def _traiter_mentions_url(texte, lien, mention):
    """Remplace les URL par lien et les mentions par mention dans le texte fourni.

    Renvoie le texte aux espaces uniformisés ou la valeur manquante initiale.
    """
    if pd.isna(texte):
        return texte

    # Traiter les liens en premier pour éviter de confondre un @ interne avec une mention.
    texte = MOTIF_URL.sub(lien, texte)
    texte = MOTIF_MENTION.sub(mention, texte)
    return " ".join(texte.split())


def supprimer_mentions_url(texte):
    """Renvoie le texte fourni sans URL ni mentions et préserve les valeurs manquantes."""
    # Un espace évite de fusionner les mots de part et d’autre du motif.
    return _traiter_mentions_url(texte, " ", " ")


def remplacer_mentions_url(texte):
    """Remplace les liens et les mentions du texte par URL et MENTION.

    Renvoie le texte transformé ou la valeur manquante initiale.
    """
    # Les marqueurs conservent le type d’indice sans identifier le compte ou le lien.
    return _traiter_mentions_url(texte, "URL", "MENTION")


# Consommer le lien entier avant de chercher un # protège aussi son fragment.
# Limiter les options ASCII du motif URL à cette branche garde les accents dans \w.
_URL_OU_HASHTAG = re.compile(rf"(?ai:{MOTIF_URL.pattern})|#(?P<mot>\w+)")


def segmenter_hashtags(texte):
    """Retire les # des hashtags et espace les transitions minuscule–majuscule.

    Conserve les URL, les mentions, les espaces existants et les valeurs manquantes.
    """
    if pd.isna(texte):
        return texte

    def segmenter(correspondance):
        mot = correspondance["mot"]
        if mot is None:
            return correspondance.group()

        # Les tests Unicode reconnaissent les lettres accentuées. Comparer les
        # voisins évite de couper les sigles ou de séparer un chiffre du mot.
        resultat = [mot[0]]
        for gauche, droite in zip(mot, mot[1:]):
            if gauche.islower() and droite.isupper():
                resultat.append(" ")
            resultat.append(droite)
        return "".join(resultat)

    # Une substitution locale laisse intacts les espaces et la ponctuation
    # autour des hashtags, y compris les retours à la ligne.
    return _URL_OU_HASHTAG.sub(segmenter, texte)


# Reconnaître le lien entier avant les mentions protège son chemin et son
# fragment. Seule la branche URL ignore la casse : les marqueurs techniques
# doivent être des mots autonomes écrits exactement en capitales.
_ELEMENTS_TECHNIQUES = re.compile(
    rf"(?ai:{MOTIF_URL.pattern})|{MOTIF_MENTION.pattern}|\b(?:MENTION|URL)\b"
)


def convertir_minuscules(texte):
    """Convertit en minuscules le texte hors URL, mentions et marqueurs URL et MENTION.

    Renvoie toute valeur manquante telle quelle. Cette étape facultative
    s'applique après la segmentation des hashtags pour conserver leurs frontières.
    """
    if pd.isna(texte):
        return texte

    return _hors_motif(texte, _ELEMENTS_TECHNIQUES, str.lower)


def _hors_motif(texte, motif, transformer):
    """Transformer les intervalles libres en recopiant les correspondances intactes."""
    morceaux = []
    debut = 0
    for element in motif.finditer(texte):
        morceaux.append(transformer(texte[debut:element.start()]))
        morceaux.append(element.group())
        debut = element.end()
    morceaux.append(transformer(texte[debut:]))
    return "".join(morceaux)


# Développer avant de toucher à la ponctuation : l’apostrophe identifie
# l’auxiliaire contracté. Une simple coupure donnerait « wo » pour « won't ».
_DEVELOPPEMENTS = {
    "don't": "do not", "doesn't": "does not", "didn't": "did not",
    "can't": "can not", "couldn't": "could not", "won't": "will not",
    "wouldn't": "would not", "shouldn't": "should not", "shan't": "shall not",
    "isn't": "is not", "aren't": "are not", "wasn't": "was not", "weren't": "were not",
    "haven't": "have not", "hasn't": "has not", "hadn't": "had not",
    "mustn't": "must not", "needn't": "need not", "mightn't": "might not",
    "oughtn't": "ought not", "daren't": "dare not", "ain't": None,
}
# Les frontières Unicode excluent les sous-chaînes de mots plus longs.
# Seules les deux graphies de l’apostrophe sont rendues interchangeables.
_FORMES_CONTRACTEES = "|".join(
    re.escape(forme).replace("'", "['’]") for forme in _DEVELOPPEMENTS
)
_CONTRACTION = re.compile(rf"\b(?:{_FORMES_CONTRACTEES})\b", re.IGNORECASE)


def developper_contractions(texte):
    """Développer les contractions négatives anglaises hors éléments techniques.

    Paramètre : texte, chaîne ou valeur manquante.
    Retour : chaîne développée ou valeur manquante initiale.
    Limites : le dictionnaire laisse « ain't » intact faute de contexte.
    Seules les capitales et la majuscule initiale sont reproduites.
    """
    if pd.isna(texte):
        return texte

    def developper(motif):
        forme = motif.group()
        remplacement = _DEVELOPPEMENTS.get(forme.lower().replace("’", "'"))
        if remplacement is None:
            return forme
        if forme.isupper():
            return remplacement.upper()
        return remplacement.capitalize() if forme[0].isupper() else remplacement

    return _hors_motif(texte, _ELEMENTS_TECHNIQUES, lambda t: _CONTRACTION.sub(developper, t))


# Le nom du groupe reconnu décrit la forme du visage, sans prédire le sentiment.
_FORMES_VISAGES = {
    "curved_up": r"[:=]-?\)+",
    "curved_down": r"[:=]-?\(+",
    "wink": r";-?[\)D]+",
    "open_grin": r"[:=]-?D+(?!\w)|(?<!\w)[xX]D+(?!\w)",
    "tongue": r"[:;=]-?[pP]+(?!\w)",
    "open_mouth": r"[:=]-?[oO](?!\w)",
    "diagonal_mouth": r":-?/(?![/\w])|:-?\\(?!\w)",
    "straight_mouth": r":-?\|",
    "tear": r":['’]-?[()]",
    "star_mouth": r":-?\*+",
    # La barre distingue le cœur brisé du cœur simple. Deux groupes nommés
    # préservent cette nuance sans attribuer de sentiment. Accepter les 3
    # répétés, mais jamais le début d’un nombre comme dans <30.
    "broken_heart": r"</3+(?!\d)",
    "heart": r"<3+(?!\d)",
    "raised_eyes": r"\^_+\^",
    "tear_eyes": r"(?<!\w)[Tt]_[Tt](?!\w)",
}
_VISAGES = re.compile("|".join(
    f"(?P<{nom}>{motif})" for nom, motif in _FORMES_VISAGES.items()
))
_MARQUEUR = r"\b(?:emoji|emoticon)_\w+"
_PROTEGES = re.compile(rf"{_ELEMENTS_TECHNIQUES.pattern}|{_MARQUEUR}")


def convertir_emojis(texte):
    """Décrire les emojis et émoticônes sans leur attribuer de sentiment.

    Paramètre : texte, chaîne ou valeur manquante.
    Retour : chaîne avec marqueurs anglais séparés, ou valeur manquante initiale.
    Limites : le répertoire de visages est partiel. Cette conversion facultative
    peut regrouper des graphies différentes et uniformise alors les espaces.
    """
    if pd.isna(texte):
        return texte

    def convertir_visages(fragment):
        return _VISAGES.sub(lambda m: f" emoticon_{m.lastgroup} ", fragment)

    def convertir_fragment(fragment):
        # Les positions Unicode évitent de découper les séquences composées.
        # Ne chercher les visages que dans le texte entre deux emojis.
        morceaux = []
        debut = 0
        for occurrence in emoji.emoji_list(fragment):
            morceaux.append(convertir_visages(fragment[debut:occurrence["match_start"]]))
            nom = emoji.demojize(occurrence["emoji"], language="en").strip(":")
            morceaux.append(" emoji_" + re.sub(r"\W+", "_", nom) + " ")
            debut = occurrence["match_end"]
        morceaux.append(convertir_visages(fragment[debut:]))
        return "".join(morceaux)

    resultat = _hors_motif(texte, _PROTEGES, convertir_fragment)
    return texte if resultat == texte else " ".join(resultat.split())


# Réunir les deux répertoires protège aussi </3 : le filtre historique
# seul retirait sa barre et séparait le cœur brisé en « < 3 ».
_VISAGES_SELECTIFS = r"(?:[:;=8xX]['’]?-?[)(/\\DPpOo*|]+|<3|\^_+\^|[Tt]_[Tt])"
_EMOJIS_PONCTUATION = r"(?:[#*0-9]\ufe0f?\u20e3|[‼⁉〰〽]\ufe0f?|[^\s]\ufe0f)"
# Conserver les indices d’insistance et d’interrogation sans déduire leur polarité.
_EXPRESSIFS = re.compile(
    rf"{_EMOJIS_PONCTUATION}|{_VISAGES_SELECTIFS}|{_VISAGES.pattern}|"
    r"(?<=[^\W\d_])['’](?=[^\W\d_])|\.{3,}|…|[!?]+"
)


def traiter_ponctuation(texte):
    """Retirer la ponctuation Unicode hors formes expressives et protégées.

    Paramètre : texte, chaîne ou valeur manquante.
    Retour : chaîne aux espaces uniformisés ou valeur manquante initiale.
    Limites : les apostrophes internes sont repérées entre lettres. Les symboles
    hors ponctuation subsistent et les visages sont reconnus par heuristique.
    """
    if pd.isna(texte):
        return texte

    def separer(fragment):
        # Un espace à la place du signe évite de fusionner deux mots voisins.
        return "".join(" " if unicodedata.category(c).startswith("P") else c for c in fragment)

    def filtrer(fragment):
        return _hors_motif(fragment, _EXPRESSIFS, separer)

    return " ".join(_hors_motif(texte, _PROTEGES, filtrer).split())
