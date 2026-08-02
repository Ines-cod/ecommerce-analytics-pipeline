import json
from pathlib import Path
from typing import Any

from pymongo import ASCENDING, MongoClient
from pymongo.errors import ConnectionFailure, PyMongoError


PROJECT_ROOT = Path(__file__).resolve().parent.parent
MONGO_URI = "mongodb://localhost:27017/"
DATABASE_NAME = "ecommerce_analytics"

FILES_AND_COLLECTIONS = {
    "users.json": "users",
    "products.json": "products",
    "categories.json": "categories",
    "transactions.json": "transactions",
}


def load_json(file_path: Path) -> list[dict[str, Any]]:
    """Read a JSON array from disk."""
    if not file_path.exists():
        raise FileNotFoundError(f"Missing required file: {file_path}")

    with file_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError(f"{file_path.name} must contain a JSON array.")

    return data


def insert_in_batches(collection, documents: list[dict[str, Any]], batch_size: int = 5000) -> None:
    """Insert documents in manageable batches."""
    for start in range(0, len(documents), batch_size):
        batch = documents[start : start + batch_size]
        collection.insert_many(batch, ordered=False)


def main() -> None:
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)

    try:
        client.admin.command("ping")
        print("Connected to MongoDB successfully.")

        database = client[DATABASE_NAME]

        for filename, collection_name in FILES_AND_COLLECTIONS.items():
            file_path = PROJECT_ROOT / filename
            documents = load_json(file_path)
            collection = database[collection_name]

            collection.drop()
            insert_in_batches(collection, documents)

            count = collection.count_documents({})
            print(f"{collection_name}: {count:,} documents loaded")

        # Indexes used in our analytical queries.
        database.users.create_index([("user_id", ASCENDING)], unique=True)
        database.products.create_index([("product_id", ASCENDING)], unique=True)
        database.categories.create_index([("category_id", ASCENDING)], unique=True)
        database.transactions.create_index([("transaction_id", ASCENDING)], unique=True)
        database.transactions.create_index([("user_id", ASCENDING)])
        database.transactions.create_index([("session_id", ASCENDING)])
        database.transactions.create_index([("items.product_id", ASCENDING)])

        print("\nMongoDB indexes created successfully.")
        print(f"Database ready: {DATABASE_NAME}")

    except (ConnectionFailure, PyMongoError, FileNotFoundError, ValueError) as error:
        print(f"MongoDB loading failed: {error}")
        raise
    finally:
        client.close()


if __name__ == "__main__":
    main()