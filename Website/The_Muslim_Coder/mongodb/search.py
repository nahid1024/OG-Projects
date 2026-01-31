import pprint
from pymongo import MongoClient


printer=pprint.PrettyPrinter()
#connection="mongodb://localhost:27017"
connection = 'mongodb+srv://nahid:khan2019@project.ncsynjh.mongodb.net/test'
client=MongoClient(connection)

#db=client.list_database_names()
#print(db)
db=client.articlesaboutcoding
#print(db.list_collection_names())
collection=db.articlesaboutcoding

def fuzzy_matching():
    result=collection.aggregate([
        {
            "$search":{
                "index":"language_search",
                "text":{
                    "query":"history",
                    "path":"category",
                    
                }
            }
        }
    ])
    printer.pprint(list(result))

fuzzy_matching()
