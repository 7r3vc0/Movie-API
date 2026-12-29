import os
from datetime import datetime
from pymongo import MongoClient
from bson import ObjectId

client = MongoClient(os.environ["MONGODB_URI"])
db = client["movies_db"]
movies = db["movies"]

new_movie = {
    "title": "Maestro Test Movie",
    "year": 2024,
    "runtime_minutes": 120,
    "created_at": datetime.utcnow(),
}

result = movies.insert_one(new_movie)
print("Inserted id:", result.inserted_id)

filter_doc = {"_id": ObjectId(result.inserted_id)}
update_doc = {"$set": {"runtime_minutes": 125}}

update_result = movies.update_one(filter_doc, update_doc)
print("Matched:", update_result.matched_count, "Modified:", update_result.modified_count)

cursor = movies.find({"_id": ObjectId(result.inserted_id)})

for movie in cursor:
    print(movie)

delete_result = movies.delete_one({"_id": result.inserted_id})
print("Deleted:", delete_result.deleted_count)