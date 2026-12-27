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


# Apr?s le pr?fixe, la classe finale exclut la ponctuation de fin de phrase.
# Les hashtags et emojis restent hors des caract?res admis dans le lien.
_URL = re.compile(
    r"(?:https?://|www\.)[a-z0-9][a-z0-9._~:/?@!$&*+,;=%-]*[a-z0-9_~/%=-]",
    re.IGNORECASE | re.ASCII,
)
# Le @ ne doit pas suivre un caract?re de mot, pour ?pargner les adresses mail.
# Le nom accepte les lettres ASCII, les chiffres et le soulignement.
_MENTION = re.compile(r"(?<!\w)@[A-Za-z0-9_]+")


def _traiter_mentions_url(texte, lien, mention):
    """Renvoie le texte avec les substituts lien et mention, ou la valeur manquante re?ue."""
    if pd.isna(texte):
        return texte

    # Un @ interne ? une URL risquerait de passer pour une mention.
    texte = _URL.sub(lien, texte)
    texte = _MENTION.sub(mention, texte)
    return " ".join(texte.split())


def supprimer_mentions_url(texte):
    """Renvoie le texte fourni sans URL ni mentions et conserve les valeurs manquantes."""
    # Un espace ?vite de fusionner les fragments de part et d?autre du motif.
    return _traiter_mentions_url(texte, " ", " ")


def remplacer_mentions_url(texte):
    """Renvoie le texte fourni avec les marqueurs URL et MENTION, ou la valeur manquante re?ue."""
    # Garder la pr?sence et le type du motif sans exposer son identit? au mod?le.
    return _traiter_mentions_url(texte, "URL", "MENTION")
