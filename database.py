

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-6c2136e496cc4bba8b8ad1673cc850d0-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY0Njc3NjcsInAiOnsicm9hIjp7Im5zIjpbIjQyNjhkODdjLTY5MWYtNDBlNS1iODBjLTJmNDczZjFlMzI3ZiJdfSwicnciOnsibnMiOlsiNDI2OGQ4N2MtNjkxZi00MGU1LWI4MGMtMmY0NzNmMWUzMjdmIl19fSwicmlkIjoiODViMzNlYjgtZmJlMS00MjYzLThlZjEtOTg4MmY5NTkxMTI1In0.jyb0vTVaQ0XSz00llW54wFgz_-Ir0lituYoa87_GTFn9VcRRLzzct4Pdgf1-6riwcs1NW-15zLx9ZNUjVPfOCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

