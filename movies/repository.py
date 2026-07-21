"""Raw data access — top-level functions (functional style)."""

from .models import MOVIES


def get_all_movies():
    return MOVIES


def get_movie_by_id(movie_id: int):
    movie_by_id = None
    for movie in MOVIES:
        if movie["ID"] == movie_id:
            movie_by_id = movie
            break
    return movie_by_id


def get_movies_by_genre(genre: str):
    movies_by_genre = []
    for movie in MOVIES:
        if movie["GENRE"].lower() == genre.lower():
            movies_by_genre.append(movie)
    return movies_by_genre


def get_movies_by_year(year_of_release: int):
    movies_by_year = []
    for movie in MOVIES:
        if movie["YEAROFRELEASE"] == year_of_release:
            movies_by_year.append(movie)
    return movies_by_year


def create_movie(movie_data: dict):
    MOVIES.append(movie_data)
    return movie_data


def update_movie(movie_id: int, updated_movie: dict):
    for index, movie in enumerate(MOVIES):
        if movie["ID"] == movie_id:
            MOVIES[index] = updated_movie
            return MOVIES[index]
    return None


def delete_movie(movie_id: int):
    for index, movie in enumerate(MOVIES):
        if movie["ID"] == movie_id:
            deleted_movie = MOVIES.pop(index)
            return deleted_movie
    return None
