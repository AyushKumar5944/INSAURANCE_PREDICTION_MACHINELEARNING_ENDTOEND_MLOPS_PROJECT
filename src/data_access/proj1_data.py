import sys
from typing import Optional
import certifi
import numpy as np
import pandas as pd

from src.configuration.mongo_db_connection import MongoDBClient
from src.constants import DATABASE_NAME
from src.exception import MyException


class Proj1Data:
    """
    A class to export MongoDB records as a pandas DataFrame.
    """

    def __init__(self) -> None:
        """
        Initializes the MongoDB client connection.
        """
        try:
            self.mongo_client = MongoDBClient(database_name=DATABASE_NAME)
        except Exception as e:
            raise MyException(e, sys)

    def export_collection_as_dataframe(
        self, collection_name: str, database_name: Optional[str] = None
    ) -> pd.DataFrame:
        """
        Exports an entire MongoDB collection as a pandas DataFrame.
        """
        try:
            if database_name is None:
                collection = self.mongo_client.database[collection_name]
            else:
                # Use .client because MongoDBClient wraps pymongo.MongoClient
                collection = self.mongo_client.client[database_name][collection_name]

            print("Fetching data from mongoDB")
            records = list(collection.find())
            df = pd.DataFrame(records)
            print(f"Data fetched with len: {len(df)}")

            for col in ("_id", "id"):
                if col in df.columns:
                    df = df.drop(columns=[col])

            df.replace({"na": np.nan}, inplace=True)
            return df

        except Exception as e:
            raise MyException(e, sys)