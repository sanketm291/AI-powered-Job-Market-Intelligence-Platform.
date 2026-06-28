import pandas as pd

# Read raw job dataset
def load_jobs(file_path):

    try:
        jobs_df = pd.read_csv(file_path)

        print("\nJob data loaded successfully.\n")

        print(jobs_df.head())

        return jobs_df

    except Exception as e:

        print("Error while loading dataset:", e)

        return None


if __name__ == "__main__":

    dataset_path = "data/raw/jobs.csv"

    jobs = load_jobs(dataset_path)