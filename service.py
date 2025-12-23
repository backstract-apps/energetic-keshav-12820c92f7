from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from resources import ResourceManager

import httpx


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users(db: Session, resources: ResourceManager):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_bookings(db: Session, resources: ResourceManager):

    query = db.query(models.Bookings)

    bookings_all = query.all()
    bookings_all = (
        [new_data.to_dict() for new_data in bookings_all]
        if bookings_all
        else bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_all": bookings_all},
    }
    return res


async def post_bookings(
    db: Session, resources: ResourceManager, raw_data: schemas.PostBookings
):
    user_id: int = raw_data.user_id
    showtime_id: int = raw_data.showtime_id
    seats_reserved: str = raw_data.seats_reserved
    total_price: float = raw_data.total_price
    booked_at_dt: str = convert_to_datetime(raw_data.booked_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "showtime_id": showtime_id,
        "total_price": total_price,
        "booked_at_dt": booked_at_dt,
        "seats_reserved": seats_reserved,
    }
    new_bookings = models.Bookings(**record_to_be_added)
    db.add(new_bookings)
    db.commit()
    db.refresh(new_bookings)
    bookings_inserted_record = new_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_inserted_record": bookings_inserted_record},
    }
    return res


async def put_bookings_id(
    db: Session, resources: ResourceManager, raw_data: schemas.PutBookingsId
):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    showtime_id: int = raw_data.showtime_id
    seats_reserved: str = raw_data.seats_reserved
    total_price: float = raw_data.total_price
    booked_at_dt: str = convert_to_datetime(raw_data.booked_at_dt)

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))
    bookings_edited_record = query.first()

    if bookings_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "showtime_id": showtime_id,
            "total_price": total_price,
            "booked_at_dt": booked_at_dt,
            "seats_reserved": seats_reserved,
        }.items():
            setattr(bookings_edited_record, key, value)

        db.commit()
        db.refresh(bookings_edited_record)

        bookings_edited_record = (
            bookings_edited_record.to_dict()
            if hasattr(bookings_edited_record, "to_dict")
            else vars(bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_edited_record": bookings_edited_record},
    }
    return res


async def delete_bookings_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bookings_deleted = record_to_delete.to_dict()
    else:
        bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_deleted": bookings_deleted},
    }
    return res


async def get_movies(db: Session, resources: ResourceManager):

    query = db.query(models.Movies)

    movies_all = query.all()
    movies_all = (
        [new_data.to_dict() for new_data in movies_all] if movies_all else movies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movies_all": movies_all},
    }
    return res


async def post_showtimes(
    db: Session, resources: ResourceManager, raw_data: schemas.PostShowtimes
):
    movie_id: int = raw_data.movie_id
    theater_id: int = raw_data.theater_id
    screen_number: int = raw_data.screen_number
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    ticket_price: float = raw_data.ticket_price

    record_to_be_added = {
        "movie_id": movie_id,
        "theater_id": theater_id,
        "ticket_price": ticket_price,
        "screen_number": screen_number,
        "start_time_dt": start_time_dt,
    }
    new_showtimes = models.Showtimes(**record_to_be_added)
    db.add(new_showtimes)
    db.commit()
    db.refresh(new_showtimes)
    showtimes_inserted_record = new_showtimes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"showtimes_inserted_record": showtimes_inserted_record},
    }
    return res


async def put_showtimes_id(
    db: Session, resources: ResourceManager, raw_data: schemas.PutShowtimesId
):
    id: int = raw_data.id
    movie_id: int = raw_data.movie_id
    theater_id: int = raw_data.theater_id
    screen_number: int = raw_data.screen_number
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    ticket_price: float = raw_data.ticket_price

    query = db.query(models.Showtimes)
    query = query.filter(and_(models.Showtimes.id == id))
    showtimes_edited_record = query.first()

    if showtimes_edited_record:
        for key, value in {
            "id": id,
            "movie_id": movie_id,
            "theater_id": theater_id,
            "ticket_price": ticket_price,
            "screen_number": screen_number,
            "start_time_dt": start_time_dt,
        }.items():
            setattr(showtimes_edited_record, key, value)

        db.commit()
        db.refresh(showtimes_edited_record)

        showtimes_edited_record = (
            showtimes_edited_record.to_dict()
            if hasattr(showtimes_edited_record, "to_dict")
            else vars(showtimes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"showtimes_edited_record": showtimes_edited_record},
    }
    return res


async def delete_showtimes_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.Showtimes)
    query = query.filter(and_(models.Showtimes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        showtimes_deleted = record_to_delete.to_dict()
    else:
        showtimes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"showtimes_deleted": showtimes_deleted},
    }
    return res


async def get_theaters(db: Session, resources: ResourceManager):

    query = db.query(models.Theaters)

    theaters_all = query.all()
    theaters_all = (
        [new_data.to_dict() for new_data in theaters_all]
        if theaters_all
        else theaters_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"theaters_all": theaters_all},
    }
    return res


async def get_users_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_theaters_id(
    db: Session, resources: ResourceManager, raw_data: schemas.PutTheatersId
):
    id: int = raw_data.id
    name: str = raw_data.name
    city: str = raw_data.city
    seating_layout_json: str = raw_data.seating_layout_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Theaters)
    query = query.filter(and_(models.Theaters.id == id))
    theaters_edited_record = query.first()

    if theaters_edited_record:
        for key, value in {
            "id": id,
            "city": city,
            "name": name,
            "created_at_dt": created_at_dt,
            "seating_layout_json": seating_layout_json,
        }.items():
            setattr(theaters_edited_record, key, value)

        db.commit()
        db.refresh(theaters_edited_record)

        theaters_edited_record = (
            theaters_edited_record.to_dict()
            if hasattr(theaters_edited_record, "to_dict")
            else vars(theaters_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"theaters_edited_record": theaters_edited_record},
    }
    return res


async def delete_theaters_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.Theaters)
    query = query.filter(and_(models.Theaters.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        theaters_deleted = record_to_delete.to_dict()
    else:
        theaters_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"theaters_deleted": theaters_deleted},
    }
    return res


async def get_theaters_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.Theaters)
    query = query.filter(and_(models.Theaters.id == id))

    theaters_one = query.first()

    theaters_one = (
        (
            theaters_one.to_dict()
            if hasattr(theaters_one, "to_dict")
            else vars(theaters_one)
        )
        if theaters_one
        else theaters_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"theaters_one": theaters_one},
    }
    return res


async def put_users_id(
    db: Session, resources: ResourceManager, raw_data: schemas.PutUsersId
):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "first_name": first_name,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_users(
    db: Session, resources: ResourceManager, raw_data: schemas.PostUsers
):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "first_name": first_name,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_bookings_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    bookings_one = query.first()

    bookings_one = (
        (
            bookings_one.to_dict()
            if hasattr(bookings_one, "to_dict")
            else vars(bookings_one)
        )
        if bookings_one
        else bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_one": bookings_one},
    }
    return res


async def get_movies_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.Movies)
    query = query.filter(and_(models.Movies.id == id))

    movies_one = query.first()

    movies_one = (
        (movies_one.to_dict() if hasattr(movies_one, "to_dict") else vars(movies_one))
        if movies_one
        else movies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movies_one": movies_one},
    }
    return res


async def get_showtimes(db: Session, resources: ResourceManager):

    query = db.query(models.Showtimes)

    showtimes_all = query.all()
    showtimes_all = (
        [new_data.to_dict() for new_data in showtimes_all]
        if showtimes_all
        else showtimes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"showtimes_all": showtimes_all},
    }
    return res


async def post_movies(
    db: Session, resources: ResourceManager, raw_data: schemas.PostMovies
):
    title: str = raw_data.title
    runtime_minutes: int = raw_data.runtime_minutes
    rating: str = raw_data.rating
    poster_url: str = raw_data.poster_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "rating": rating,
        "poster_url": poster_url,
        "created_at_dt": created_at_dt,
        "runtime_minutes": runtime_minutes,
    }
    new_movies = models.Movies(**record_to_be_added)
    db.add(new_movies)
    db.commit()
    db.refresh(new_movies)
    movies_inserted_record = new_movies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movies_inserted_record": movies_inserted_record},
    }
    return res


async def put_movies_id(
    db: Session, resources: ResourceManager, raw_data: schemas.PutMoviesId
):
    id: int = raw_data.id
    title: str = raw_data.title
    runtime_minutes: int = raw_data.runtime_minutes
    rating: str = raw_data.rating
    poster_url: str = raw_data.poster_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Movies)
    query = query.filter(and_(models.Movies.id == id))
    movies_edited_record = query.first()

    if movies_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "rating": rating,
            "poster_url": poster_url,
            "created_at_dt": created_at_dt,
            "runtime_minutes": runtime_minutes,
        }.items():
            setattr(movies_edited_record, key, value)

        db.commit()
        db.refresh(movies_edited_record)

        movies_edited_record = (
            movies_edited_record.to_dict()
            if hasattr(movies_edited_record, "to_dict")
            else vars(movies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movies_edited_record": movies_edited_record},
    }
    return res


async def delete_movies_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.Movies)
    query = query.filter(and_(models.Movies.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        movies_deleted = record_to_delete.to_dict()
    else:
        movies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"movies_deleted": movies_deleted},
    }
    return res


async def get_showtimes_id(db: Session, resources: ResourceManager, id: int):

    query = db.query(models.Showtimes)
    query = query.filter(and_(models.Showtimes.id == id))

    showtimes_one = query.first()

    showtimes_one = (
        (
            showtimes_one.to_dict()
            if hasattr(showtimes_one, "to_dict")
            else vars(showtimes_one)
        )
        if showtimes_one
        else showtimes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"showtimes_one": showtimes_one},
    }
    return res


async def post_theaters(
    db: Session, resources: ResourceManager, raw_data: schemas.PostTheaters
):
    name: str = raw_data.name
    city: str = raw_data.city
    seating_layout_json: str = raw_data.seating_layout_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "city": city,
        "name": name,
        "created_at_dt": created_at_dt,
        "seating_layout_json": seating_layout_json,
    }
    new_theaters = models.Theaters(**record_to_be_added)
    db.add(new_theaters)
    db.commit()
    db.refresh(new_theaters)
    theaters_inserted_record = new_theaters.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"theaters_inserted_record": theaters_inserted_record},
    }
    return res


async def post_set_catch(
    db: Session, resources: ResourceManager, raw_data: schemas.PostSetCatch
):
    key: str = raw_data.key
    key1: str = raw_data.key1

    # Cache Set Operation - Platform Provisioned
    try:
        resource_id, resource_type = resources.get_resource_info(
            "resource_cache_a78a966082b746d8bfa4da0d940cccdf"
        )
        api_base_path = resources.get_api_base_path(resource_type)

        async with httpx.AsyncClient() as client:
            set_response = await client.post(
                f"{resources.platform_base_url}{api_base_path}/{resource_id}/keys/{key}",
                headers=await resources.get_platform_auth_headers(),
                json={"value": key1, "metadata": {}},
            )

        if set_response.status_code in [200, 201]:
            response_data = set_response.json()
            test43986945 = {
                "success": True,
                "key": key,
                "value": key1,
                "ttl": response_data.get("ttl"),
                "size": response_data.get("size", len(str(key1).encode("utf-8"))),
                "metadata": response_data.get("metadata", {}),
            }
        else:
            test43986945 = {
                "success": False,
                "error": f"HTTP {set_response.status_code}: {set_response.text}",
                "key": key,
            }
    except Exception as e:
        test43986945 = {"success": False, "error": str(e), "key": key}

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"test43986945": test43986945},
    }
    return res


async def post_get_catch(
    db: Session, resources: ResourceManager, raw_data: schemas.PostGetCatch
):
    key1: str = raw_data.key1
    key2: str = raw_data.key2

    # Cache Get Operation - Platform Provisioned
    try:
        resource_id, resource_type = resources.get_resource_info(
            "resource_cache_a78a966082b746d8bfa4da0d940cccdf"
        )
        api_base_path = resources.get_api_base_path(resource_type)

        async with httpx.AsyncClient() as client:
            get_response = await client.get(
                f"{resources.platform_base_url}{api_base_path}/{resource_id}/keys/{key1}",
                headers=await resources.get_platform_auth_headers(),
            )

        if get_response.status_code == 200:
            response_data = get_response.json()
            test = {
                "success": True,
                "key": key1,
                "value": response_data.get("value"),
                "exists": response_data.get("exists", True),
                "ttl": response_data.get("ttl"),
                "size": response_data.get("size"),
            }
        elif get_response.status_code == 404:
            test = {
                "success": True,
                "key": key1,
                "value": None,
                "exists": False,
                "ttl": -2,
                "size": 0,
            }
        else:
            test = {
                "success": False,
                "error": f"HTTP {get_response.status_code}: {get_response.text}",
                "key": key1,
                "exists": False,
            }
    except Exception as e:
        test = {"success": False, "error": str(e), "key": key1, "exists": False}

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"test": test},
    }
    return res
