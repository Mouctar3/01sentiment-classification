import html
import re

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
_PROTECTION_CASSE = re.compile(
    rf"(?ai:{MOTIF_URL.pattern})|{MOTIF_MENTION.pattern}|\b(?:MENTION|URL)\b"
)


def convertir_minuscules(texte):
    """Convertit en minuscules le texte hors URL, mentions et marqueurs URL et MENTION.

    Renvoie toute valeur manquante telle quelle. Cette étape facultative
    s'applique après la segmentation des hashtags pour conserver leurs frontières.
    """
    if pd.isna(texte):
        return texte

    # Recopier les éléments protégés à l'identique, sans découper sur les
    # espaces : les séparateurs, retours à la ligne et signes restent en place.
    morceaux = []
    debut = 0
    for element in _PROTECTION_CASSE.finditer(texte):
        morceaux.append(texte[debut:element.start()].lower())
        morceaux.append(element.group())
        debut = element.end()
    morceaux.append(texte[debut:].lower())
    return "".join(morceaux)
