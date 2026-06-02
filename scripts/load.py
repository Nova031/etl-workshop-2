from pathlib import Path
from sqlalchemy import create_engine

BASE_DIR = Path(__file__).resolve().parent.parent

def save_csv(df):
    output_path = BASE_DIR / "output" / "spotify_grammy_merged.csv"
    df.to_csv(output_path, index=False)

    

def load_to_postgres(df):

    engine = create_engine(
        "postgresql://postgres:nova@localhost/spotify_dw"
    )

    df.to_sql(
        "fact_music",
        engine,
        if_exists="replace",
        index=False
    )