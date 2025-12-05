from fastapi import FastAPI
from recommend import recommend

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Movie Recommendation API is running"}

@app.get("/recommend")
def get_recommendations(movie: str):
    result = recommend(movie)
    return {"movie": movie, "recommendations": result}
