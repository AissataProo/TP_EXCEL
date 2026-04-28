from utils import get_data, clean_data


def main():
    # Récupérer les données
    url = "https://minio.lab.sspcloud.fr/fabienhos/td-reporting-financial/financial_data.parquet"
    df = get_data(url)

    # Nettoyer les données
    df = clean_data(df)

    print(df.head())


if __name__ == "__main__":
    main()
