from pymongo import MongoClient

uri = "mongodb+srv://USERNAME:PASSWORD@class.bhnpulj.mongodb.net/"
client = MongoClient(uri)
db = client["mydatabase"]

print(client.list_database_names())

# INSERT
#  db["users"].insert_one({"name": "Timmy", "age": 44, "size": "large"})

# SELECT
print('SELECT:')
users = client["mydatabase"]["users"]
for doc in users.find():
    print(doc)

# SELECT WHERE
print('WHERE:')
for doc in users.find({"name": "Eli"}):
    print(doc)

# SELECT WHERE GREATER THAN
print('WHERE GREATER:')
for doc in users.find({"age": {"$gt": 25}}):
    print(doc)
