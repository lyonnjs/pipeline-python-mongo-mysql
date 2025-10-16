import requests
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi



def connect_mongo():
    # Replace the uri string with your MongoDB deployment's connection string.
    uri = "mongodb+srv://layonrojas:54321@cluster-pipeline.mgqouvs.mongodb.net/?retryWrites=true&w=majority&appName=Cluster-pipeline"
    client = MongoClient(uri, server_api=ServerApi('1'))
    return client

def create_connect_db(client, db_name):
    db = client[db_name]
    return db

def create_connect_collection(db, col_name):
    collection = db[col_name]
    return collection

def extract_api_data(url):
    response = requests.get(url)
    return response.json()

def insert_data(col, data):
    docs = col.insert_many(data)
    n_docs_inseridos = len(docs.inserted_ids)
    return n_docs_inseridos

if __name__ == "__main__":
    client = connect_mongo()
    db = create_connect_db(client, "produtos_db")
    collection = create_connect_collection(db, "produtos_col")
    
    data = extract_api_data("https://labdados.com/produtos")
    print(f"Total de documentos extraídos da API: {len(data)}")
    
    # n_docs = insert_data(collection, data)
    # print(f"Total de documentos inseridos no MongoDB: {n_docs}")

    client.close()

