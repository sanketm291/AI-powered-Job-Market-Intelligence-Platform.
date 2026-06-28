import pandas as pd

from db import engine


def load_data_to_database(file_path):

    try:
        jobs_df = pd.read_csv(file_path)

        jobs_df.to_sql(
            name="jobs",
            con=engine,
            if_exists="replace",
            index=False
        )

        print("\nData loaded successfully into PostgreSQL.")

    except Exception as e:
        print("Database Load Error:", e)


if __name__ == "__main__":

    dataset_path = "data/raw/processed/clean_jobs.csv"

    load_data_to_database(dataset_path)