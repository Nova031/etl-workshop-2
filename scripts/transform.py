import pandas as pd

def clean_spotify(df):

    df = df.drop_duplicates()

    df['artists'] = (
        df['artists']
        .astype(str)
        .str.lower()
        .str.strip()
    )

    return df


def clean_grammy(df):

    df = df.drop_duplicates()

    df['artist'] = (
        df['artist']
        .astype(str)
        .str.lower()
        .str.strip()
    )

    return df


def merge_data(spotify, grammy):

    grammy = grammy[
        [
            'year',
            'artist',
            'category',
            'winner'
        ]
    ]

    merged = pd.merge(
        spotify,
        grammy,
        left_on='artists',
        right_on='artist',
        how='inner'
    )

    return merged