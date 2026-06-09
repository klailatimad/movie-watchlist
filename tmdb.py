import os
from urllib import response
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

TMDB_API_KEY = os.getenv("TMDB_API_KEY") or st.secrets.get("TMDB_API_KEY")
BASE_URL = "https://api.themoviedb.org/3"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"


def search_movie(movie_name):
    url = f"{BASE_URL}/search/movie"

    params = {
        "api_key": TMDB_API_KEY,
        "query": movie_name,
        "language": "en-US"
    }

    response = requests.get(url, params=params)
    if response.status_code == 401:
        raise Exception("TMDB API key is missing or invalid. Check Streamlit Cloud secrets.")

    response.raise_for_status()
    results = response.json().get("results", [])

    if not results:
        return None

    movie = results[0]

    release_date = movie.get("release_date", "")
    release_year = release_date[:4] if release_date else "Unknown"

    poster_path = movie.get("poster_path")
    poster_url = f"{IMAGE_BASE_URL}{poster_path}" if poster_path else ""

    return {
        "title": movie.get("title"),
        "release_year": release_year,
        "summary": movie.get("overview"),
        "poster_url": poster_url,
        "rating": movie.get("vote_average")
    }
