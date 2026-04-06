

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-369dc7f2020a4da7a955bce9959b983d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU1MTg2NzcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2NTI4LWUzMDEtNzU2YS1hMDE3LWVjNzFmYTE1YjU1NSJdfSwicnciOnsibnMiOlsiMDE5ZDY1MjgtZTMwMS03NTZhLWEwMTctZWM3MWZhMTViNTU1Il19fSwicmlkIjoiNGY4MGFlOTItZTEyYS00OWNiLThkZjAtNTUwMDZmM2UzMTA1In0.vC3OK6qGwHyhrHw8UMoeugQ1VUn-HFG0HqhhVksOjfI-V08BHhCkAnfSbbqBI5oNheXpfoX6pZiZdUI4YeuvDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

