import os
import sys
import certifi
import pymongo
from dotenv import load_dotenv

from src.constants import DATABASE_NAME, MONGODB_URL_KEY
from src.exception import MyException
from src.logger import logging

load_dotenv()

ca = certifi.where()


class MongoDBClient:
    """Establishes and shares a MongoDB client connection."""

    client = None

    def __init__(self, database_name: str = DATABASE_NAME) -> None:
        try:
            if MongoDBClient.client is None:
                mongo_db_url = (os.getenv(MONGODB_URL_KEY) or "").strip()
                if not mongo_db_url:
                    raise ValueError(
                        f"Environment variable '{MONGODB_URL_KEY}' is not set."
                    )

                client = pymongo.MongoClient(
                    mongo_db_url,
                    tlsCAFile=ca,
                    serverSelectionTimeoutMS=10000,
                    connectTimeoutMS=10000,
                    socketTimeoutMS=20000,
                )
                client.admin.command("ping")
                MongoDBClient.client = client

            self.client = MongoDBClient.client
            self.database = self.client[database_name]
            self.database_name = database_name
            logging.info("MongoDB connection successful.")

        except Exception as e:
            MongoDBClient.client = None
            raise MyException(e, sys)