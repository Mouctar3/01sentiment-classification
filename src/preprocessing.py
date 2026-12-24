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


def normaliser_texte(texte):
    """Décode les entités HTML et uniformise les espaces sans altérer les valeurs manquantes."""
    if pd.isna(texte):
        return texte

    # Exiger le point-virgule pour préserver les fragments comme « &not ».
    entites = r"&(?:#[0-9]+|#[xX][0-9a-fA-F]+|[a-zA-Z][a-zA-Z0-9]*);"
    decode = re.sub(entites, lambda motif: html.unescape(motif.group()), texte)
    return " ".join(decode.split())
