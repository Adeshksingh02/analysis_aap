import pandas as pd

def clean_data(df):
    # Remove unnamed columns
    df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

    # Drop duplicates
    df = df.drop_duplicates()

    # Fill missing values
    df = df.fillna(method='ffill')

    return df