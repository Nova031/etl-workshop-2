import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def extract_spotify():
    return pd.read_csv(BASE_DIR / "data" / "spotify_dataset.csv")

def extract_grammy():
    return pd.read_csv(BASE_DIR / "data" / "the_grammy_awards.csv")