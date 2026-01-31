import os
import pprint
from pymongo import MongoClient


connection="mongodb://localhost:27017"
#connection = 'mongodb+srv://nahid:khan2019@project.ncsynjh.mongodb.net/test'
client=MongoClient(connection)

#db=client.list_database_names()
#print(db)
db=client.articlesaboutcoding
#print(db.list_collection_names())
collection=db.articlesaboutcoding
def insert():
    collection=db.articlesaboutcoding
    data={
        "name":"Nahid Khan",
        "email":"nahid@gmail.com"
    }
    ids = collection.insert_one(data).inserted_id
    print(ids)

#insert()

def insert_many():
    collection=db.articlesaboutcoding
    names=['nahid','mahi','tasin','uddipto','tanim','ali','dipto','tirtho']
    ages=[18,20,50,86,45,43,34]
    docs=[]
    for name,age in zip(names,ages):
        doc={'name':name,'age':age}
        docs.append(doc)
    collection.insert_many(docs)

#insert_many()
printer=pprint.PrettyPrinter()

def find_doc():
    people=collection.find()

    for name in people:
        printer.pprint(name['name'])    
    
#find_doc()

def find_any():
    #person=collection.find_one({'name ':'nahid'}) #collection.find({'name ':'nahid'}) will return all docs corresponding this field
    person=collection.find({})
    for i in person:
        printer.pprint(i)

#find_any()

def count_all():
    count=collection.count_documents(filter={'name':'nahid'}) #filter={} to get all
    print(count)

#count_all()

def find_by_id(pid):
    from bson.objectid import ObjectId
    _id = ObjectId(pid)
    person=collection.find_one({'_id':_id})
    print(person['title'])

find_by_id('62b748f514866d93961f1fcc')

def update(pid):
    from bson.objectid import ObjectId
    _id = ObjectId(pid)

    update={
        #"$set":{"name":'nahid vai'},
        "$rename":{'name':"full_name"}
    }
    #update={
    #    "$set":{"new":'nahid vai'},
    #}
    collection.update_many({},update)#{'$unset':{'new':''}} to unset


#update('62b6a138db1d4547571b23c7')

def replace_doc(pid):
    from bson.objectid import ObjectId
    _id = ObjectId(pid)

    new_doc={
        'name':'Nahid Khan',
        'age':22
    }
    collection.replace_one({'_id':_id},new_doc)

#replace_doc('62b6a138db1d4547571b23c7')

def delete_doc(pid):
    from bson.objectid import ObjectId
    _id = ObjectId(pid)
    collection.delete_one({'_id':_id})
#delete_doc('62b6a138db1d4547571b23c7')
