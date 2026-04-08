from pymongo import MongoClient 
client=MongoClient("mongodb+srv://saudyad42_db_user:UhH8II1aPfJCIScz@cluster0.brxscrm.mongodb.net/")
database=client["URL_shortner"]
collection=database["URLs"]