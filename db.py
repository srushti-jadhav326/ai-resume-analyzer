import os

import certifi
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ValueError("DATABASE_URL not found in .env file")

connect_args = {}
if DATABASE_URL.startswith("mysql"):
    # TiDB Cloud needs an encrypted, verified connection
    connect_args = {
        "ssl_ca": certifi.where(),
        "ssl_verify_cert": True,
        "ssl_verify_identity": True,
    }

engine = create_engine(DATABASE_URL, pool_pre_ping=True, connect_args=connect_args)
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)
