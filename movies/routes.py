"""HTTP endpoints & routers — thin handlers calling services."""

from fastapi import APIRouter, Body, Path, Query  # type: ignore

from . import services
from .schemas import Movie

router = APIRouter()


@router.get("/movies")
async def get_all_movies():
    return services.get_all_movies()


@router.post("/movies")
async def create_movie(new_movie: Movie):
    return services.create_movie(new_movie)


@router.get("/movies/{movie_id}")
async def get_movie_by_id(movie_id: int = Path(..., gt=0)):
    return services.get_movie_by_id(movie_id)


@router.get("/moviesgenre")
async def get_movies_by_genre(genre: str = Query(..., min_length=3, max_length=50)):
    return services.get_movies_by_genre(genre)


@router.get("/movies/year/{year_of_release}")
def get_movies_by_year(year_of_release: int = Path(..., ge=1800)):
    return services.get_movies_by_year(year_of_release)


@router.put("/movies/{movie_id}")
async def update_movie(movie_id: int = Path(..., gt=0), updated_movie: dict = Body(...)):
    return services.update_movie(movie_id, updated_movie)


@router.delete("/movies/{movie_id}")
async def delete_movie(movie_id: int = Path(..., gt=0)):
    return services.delete_movie(movie_id)
