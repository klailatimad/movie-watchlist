import sqlite3

DB_NAME = "movies.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            release_year TEXT,
            summary TEXT,
            poster_url TEXT,
            rating REAL,
            watched INTEGER DEFAULT 0,
            streaming_app TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_movie(title, release_year, summary, poster_url, rating, streaming_app=""):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO movies 
        (title, release_year, summary, poster_url, rating, streaming_app)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (title, release_year, summary, poster_url, rating, streaming_app))

    conn.commit()
    conn.close()


def get_movies():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        SELECT id, title, release_year, summary, poster_url, rating, watched, streaming_app
        FROM movies
        ORDER BY title
    """)

    movies = cur.fetchall()
    conn.close()
    return movies


def mark_watched(movie_id, watched):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute(
        "UPDATE movies SET watched = ? WHERE id = ?",
        (1 if watched else 0, movie_id)
    )

    conn.commit()
    conn.close()


def delete_movie(movie_id):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("DELETE FROM movies WHERE id = ?", (movie_id,))

    conn.commit()
    conn.close()
