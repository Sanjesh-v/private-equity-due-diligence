import pandas as pd


def load_financials(path):
    return pd.read_csv(path)


def calculate_growth(df):

    df["Revenue_Growth_%"] = (
        df["Revenue_Cr"].pct_change() * 100
    )

    return df


def calculate_ebitda_margin(df):

    df["EBITDA_Margin_%"] = (
        df["EBITDA_Cr"] / df["Revenue_Cr"]
    ) * 100

    return df


def calculate_cagr(df):

    beginning = df["Revenue_Cr"].iloc[0]
    ending = df["Revenue_Cr"].iloc[-1]

    years = len(df) - 1

    cagr = (
        (ending / beginning) ** (1 / years) - 1
    ) * 100

    return round(cagr, 2)