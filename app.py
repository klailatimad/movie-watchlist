import streamlit as st
from db import init_db, add_movie, get_movies, mark_watched, delete_movie
from tmdb import search_movie

st.set_page_config(
    page_title="Movie Watchlist",
    page_icon="🎬",
    layout="wide"
)

init_db()

st.title("🎬 Movie Watchlist")

with st.sidebar:
    st.header("Add Movie")

    movie_name = st.text_input("Movie name")
    streaming_app = st.text_input("Available on", placeholder="Netflix, Prime, Disney+, etc.")

    if st.button("Search and Add"):
        if movie_name:
            movie = search_movie(movie_name)

            if movie:
                add_movie(
                    title=movie["title"],
                    release_year=movie["release_year"],
                    summary=movie["summary"],
                    poster_url=movie["poster_url"],
                    rating=movie["rating"],
                    streaming_app=streaming_app
                )
                st.success(f"Added {movie['title']}")
                st.rerun()
            else:
                st.error("Movie not found.")
        else:
            st.warning("Enter a movie name.")

    st.divider()

    filter_status = st.radio(
        "Filter",
        ["All", "Unwatched", "Watched"]
    )

movies = get_movies()

if filter_status == "Unwatched":
    movies = [m for m in movies if m[6] == 0]
elif filter_status == "Watched":
    movies = [m for m in movies if m[6] == 1]

if not movies:
    st.info("No movies yet.")
else:
    movies_per_row = 4 # Edit to 2 for better mobile view

    for i in range(0, len(movies), movies_per_row):
        row_movies = movies[i:i + movies_per_row]
        cols = st.columns(movies_per_row)

        for col, movie in zip(cols, row_movies):
            movie_id, title, year, summary, poster_url, rating, watched, streaming_app = movie

            short_summary = (
                summary[:120] + "..."
                if summary and len(summary) > 120
                else summary
            )

            with col:
                with st.container(border=True):
                    if poster_url:
                        st.image(poster_url, use_container_width=True)
                    else:
                        st.write("No poster")

                    st.markdown(f"#### {title} ({year})")
                    st.write(f"⭐ {rating:.1f}/10")

                    if streaming_app:
                        st.write(f"📺 {streaming_app}")
                    else:
                        st.write("📺 Unknown")

                    st.caption(short_summary or "No summary available.")

                    watched_checked = st.checkbox(
                        "Watched",
                        value=bool(watched),
                        key=f"watched_{movie_id}"
                    )

                    if watched_checked != bool(watched):
                        mark_watched(movie_id, watched_checked)
                        st.rerun()

                    if st.button("Delete", key=f"delete_{movie_id}"):
                        delete_movie(movie_id)
                        st.rerun()