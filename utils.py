"""Utility functions for financial reporting"""

import pandas as pd
# utile pour lire du parquet


# def get_data(url: str) -> pd.DataFrame:
#     return pd.read_parquet(url)

# if __name__ == "__main__":
#     url = "https://minio.lab.sspcloud.fr/fabienhos/td-reporting-financial/financial_data.parquet"
#     df = get_data(url)
#     print(df.head())


def get_data(url: str) -> pd.DataFrame:
    return pd.read_parquet(url)


# if __name__ == "__main__":
#     main()


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.assign(
        score=df["score"].fillna("S"),
        score_prev=df["score_prev"].fillna("N"),
        saisie=df["id_agent"].apply(lambda x: "AUTO" if x == "AUTO" else "MANUEL"),
    )
    return df
