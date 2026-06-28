import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def recommend_jobs(user_skills):

    jobs_df = pd.read_csv(
        "data/raw/processed/clean_jobs.csv"
    )

    documents = jobs_df["skills"].tolist()

    documents.append(user_skills.lower())

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity_scores = cosine_similarity(
        tfidf_matrix[-1],
        tfidf_matrix[:-1]
    )

    jobs_df["similarity_score"] = similarity_scores[0]

    recommended_jobs = jobs_df.sort_values(
        by="similarity_score",
        ascending=False
    )

    return recommended_jobs[
        ["title",
         "company",
         "location",
         "similarity_score"]
    ].head(5)


if __name__ == "__main__":

    skills = "python sql aws"

    recommendations = recommend_jobs(skills)

    print("\nRecommended Jobs:\n")

    print(recommendations)