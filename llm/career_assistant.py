import pandas as pd
import chromadb

from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Initialize ChromaDB
client = chromadb.Client()

collection = client.get_or_create_collection(
    name="job_market"
)


def load_jobs_into_vector_db():

    jobs_df = pd.read_csv(
        "data/raw/processed/clean_jobs.csv"
    )

    for index, row in jobs_df.iterrows():

        document = f"""
        Job Title: {row['title']}
        Company: {row['company']}
        Location: {row['location']}
        Skills: {row['skills']}
        Salary: {row['salary']}
        """

        embedding = model.encode(document).tolist()

        collection.add(
            ids=[str(index)],
            documents=[document],
            embeddings=[embedding]
        )

    print("Jobs stored in Vector DB.")


def search_jobs(query):

    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    return results["documents"][0]


if __name__ == "__main__":

    load_jobs_into_vector_db()

    query = "Jobs requiring Python and AWS"

    results = search_jobs(query)

    print("\nRelevant Jobs:\n")

    for job in results:
        print(job)