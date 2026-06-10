import pandas as pd

def load_data(file):
    df = pd.read_csv(file)

    df['Order Date'] = pd.to_datetime(df['Order Date'])

    return df