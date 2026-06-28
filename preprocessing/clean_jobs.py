import pandas as pd


def clean_job_data(input_path, output_path):

    try:
        # Load raw dataset
        jobs_df = pd.read_csv(input_path)

        print("\nRaw Dataset Shape:", jobs_df.shape)

        # Remove duplicate records
        jobs_df.drop_duplicates(inplace=True)

        # Remove rows with missing values
        jobs_df.dropna(inplace=True)

        # Standardize text columns
        text_columns = ["title", "company", "location", "skills"]

        for column in text_columns:
            jobs_df[column] = jobs_df[column].str.strip().str.lower()

        # Standardize location names
        jobs_df["location"] = jobs_df["location"].replace({
            "bangalore": "bengaluru"
        })

        # Save cleaned dataset
        jobs_df.to_csv(output_path, index=False)

        print("\nData cleaned successfully.")
        print("Cleaned Dataset Shape:", jobs_df.shape)

        print("\nSample Cleaned Data:\n")
        print(jobs_df.head())

    except Exception as e:
        print("Error during data cleaning:", e)


if __name__ == "__main__":

    input_file = "data/raw/jobs.csv"

    output_file = "data/raw/processed/clean_jobs.csv"

    clean_job_data(input_file, output_file)