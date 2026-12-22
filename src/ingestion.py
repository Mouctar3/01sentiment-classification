from pathlib import Path

import pandas as pd


def charger_donnees() -> pd.DataFrame:
    """Charge les tweets bruts depuis le dossier de données du projet."""
    racine = Path(__file__).resolve().parents[1]
    return pd.read_csv(racine / "data" / "raw" / "Tweets.csv")
