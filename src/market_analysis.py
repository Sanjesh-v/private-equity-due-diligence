import pandas as pd


def load_market_data(path):
    return pd.read_csv(path)


def industry_cagr(df):

    beginning = df["Industry_Size_Cr"].iloc[0]
    ending = df["Industry_Size_Cr"].iloc[-1]

    years = len(df) - 1

    cagr = (
        (ending / beginning) ** (1 / years) - 1
    ) * 100

    return round(cagr, 2)