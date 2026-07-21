"""Business rules & logic — top-level functions (functional style)."""

from . import repository
from .schemas import Movie


def get_all_movies():
    return repository.get_all_movies()


def get_movie_by_id(movie_id: int):
    return repository.get_movie_by_id(movie_id)


def get_movies_by_genre(genre: str):
    return repository.get_movies_by_genre(genre)


def get_movies_by_year(year_of_release: int):
    return repository.get_movies_by_year(year_of_release)


def create_movie(new_movie: Movie):
    movie_data = new_movie.dict()
    created = repository.create_movie(movie_data)
    return {"message": "Movie created successfully", "movie": created}


def update_movie(movie_id: int, updated_movie: dict):
    result = repository.update_movie(movie_id, updated_movie)
    if result is None:
        return None
    return {"message": "Movie updated successfully", "movie": result}


def delete_movie(movie_id: int):
    deleted = repository.delete_movie(movie_id)
    if deleted is None:
        return None
    return {"message": "Movie deleted successfully", "movie": deleted}
