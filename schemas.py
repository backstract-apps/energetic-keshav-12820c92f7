from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Movies(BaseModel):
    title: Optional[str]=None
    runtime_minutes: Optional[int]=None
    rating: Optional[str]=None
    poster_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMovies(BaseModel):
    title: Optional[str]=None
    runtime_minutes: Optional[int]=None
    rating: Optional[str]=None
    poster_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Theaters(BaseModel):
    name: Optional[str]=None
    city: Optional[str]=None
    seating_layout_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTheaters(BaseModel):
    name: Optional[str]=None
    city: Optional[str]=None
    seating_layout_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Showtimes(BaseModel):
    movie_id: Optional[int]=None
    theater_id: Optional[int]=None
    screen_number: Optional[int]=None
    start_time_dt: Optional[Any]=None
    ticket_price: Optional[float]=None


class ReadShowtimes(BaseModel):
    movie_id: Optional[int]=None
    theater_id: Optional[int]=None
    screen_number: Optional[int]=None
    start_time_dt: Optional[Any]=None
    ticket_price: Optional[float]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    user_id: Optional[int]=None
    showtime_id: Optional[int]=None
    seats_reserved: Optional[str]=None
    total_price: Optional[float]=None
    booked_at_dt: Optional[Any]=None


class ReadBookings(BaseModel):
    user_id: Optional[int]=None
    showtime_id: Optional[int]=None
    seats_reserved: Optional[str]=None
    total_price: Optional[float]=None
    booked_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostBookings(BaseModel):
    user_id: Optional[int]=None
    showtime_id: Optional[int]=None
    seats_reserved: Optional[str]=None
    total_price: Optional[Any]=None
    booked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    showtime_id: Optional[int]=None
    seats_reserved: Optional[str]=None
    total_price: Optional[Any]=None
    booked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostShowtimes(BaseModel):
    movie_id: Optional[int]=None
    theater_id: Optional[int]=None
    screen_number: Optional[int]=None
    start_time_dt: Optional[str]=None
    ticket_price: Optional[Any]=None

    class Config:
        from_attributes = True



class PutShowtimesId(BaseModel):
    id: int = Field(...)
    movie_id: Optional[int]=None
    theater_id: Optional[int]=None
    screen_number: Optional[int]=None
    start_time_dt: Optional[str]=None
    ticket_price: Optional[Any]=None

    class Config:
        from_attributes = True



class PutTheatersId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    city: Optional[str]=None
    seating_layout_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMovies(BaseModel):
    title: Optional[str]=None
    runtime_minutes: Optional[int]=None
    rating: Optional[str]=None
    poster_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMoviesId(BaseModel):
    id: int = Field(...)
    title: Optional[str]=None
    runtime_minutes: Optional[int]=None
    rating: Optional[str]=None
    poster_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTheaters(BaseModel):
    name: Optional[str]=None
    city: Optional[str]=None
    seating_layout_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSetCatch(BaseModel):
    key: str = Field(..., max_length=100)
    key1: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostGetCatch(BaseModel):
    key1: str = Field(..., max_length=100)
    key2: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteShowtimesIdQueryParams(BaseModel):
    """Query parameter validation for delete_showtimes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTheatersIdQueryParams(BaseModel):
    """Query parameter validation for delete_theaters_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTheatersIdQueryParams(BaseModel):
    """Query parameter validation for get_theaters_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMoviesIdQueryParams(BaseModel):
    """Query parameter validation for get_movies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMoviesIdQueryParams(BaseModel):
    """Query parameter validation for delete_movies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetShowtimesIdQueryParams(BaseModel):
    """Query parameter validation for get_showtimes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
