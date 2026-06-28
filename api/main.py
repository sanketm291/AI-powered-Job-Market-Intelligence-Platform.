from fastapi import FastAPI
import pandas as pd
from llm.career_assistant import (
    load_jobs_into_vector_db,
    search_jobs
)

from database.db import engine

app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "Job Market Intelligence API Running"
    }


@app.get("/jobs")
def get_all_jobs():

    query = "SELECT * FROM jobs"

    jobs_df = pd.read_sql(query, engine)

    return jobs_df.to_dict(orient="records")

@app.get("/jobs/location/{city}")
def get_jobs_by_location(city: str):

    query = f"""
    SELECT *
    FROM jobs
    WHERE location = '{city.lower()}'
    """

    jobs_df = pd.read_sql(query, engine)

    return jobs_df.to_dict(orient="records")

@app.get("/analytics/average-salary")
def average_salary():

    query = """
    SELECT title,
           AVG(salary) AS average_salary
    FROM jobs
    GROUP BY title
    """

    salary_df = pd.read_sql(query, engine)

    return salary_df.to_dict(orient="records")

@app.get("/analytics/jobs-by-location")
def jobs_by_location():

    query = """
    SELECT location,
           COUNT(*) AS total_jobs
    FROM jobs
    GROUP BY location
    ORDER BY total_jobs DESC
    """

    location_df = pd.read_sql(query, engine)

    return location_df.to_dict(orient="records")

# Load embeddings when the API starts
load_jobs_into_vector_db()


@app.get("/ai/search")
def ai_search(query: str):

    results = search_jobs(query)

    return {
        "query": query,
        "results": results
    }