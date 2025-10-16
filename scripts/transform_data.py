from extract_and_save_data import connect_mongo, create_connect_db, create_connect_collection
import pandas as pd


def visualize_data(col):
    for doc in col.find():
        print(doc)
    return doc

def rename_columns(col, col_name, new_col_name):
    col.update_many({}, {"$rename": {col_name: new_col_name}})


def select_category(col, category):
    query = {"Categoria do Produto": category}
    lista_produtos = []
    for doc in col.find(query):
        lista_produtos.append(doc)
    return lista_produtos

def make_regex(col, regex):
    query = {"Data da Compra": {"$regex": regex}}
    lista_produtos = []
    for doc in col.find(query):
        lista_produtos.append(doc)
    return lista_produtos


def create_dataframe(lista_produtos):
    df = pd.DataFrame(lista_produtos)
    return df

def format_date(df):
    df["Data da Compra"] = pd.to_datetime(df["Data da Compra"], format="%d/%m/%Y")
    df["Data da Compra"] = df["Data da Compra"].dt.strftime("%Y-%m-%d")
    return df


def save_csv(df, path):
    script_dir = path
    df.to_csv(script_dir, index=False)
    return f"Arquivo salvo em: {script_dir}"


if __name__ == "__main__":
    client = connect_mongo()
    db = create_connect_db(client, "produtos_db")
    collection = create_connect_collection(db, "produtos_col")
    print(f"Total de documentos na coleção: {collection.count_documents({})}")
    
    #renomear coluna lat e lon
    rename_columns(collection, "lat", "Latitude")
    rename_columns(collection, "lon", "Longitude")
    print("Colunas renomeadas")


    #selecionar produtos da categoria livros
    lista_livros = select_category(collection, "livros")
    df_livros = create_dataframe(lista_livros)
    df_livros = format_date(df_livros)
    print(df_livros.head())
    
    
    #selecionar produtos comprados em 2021
    lista_produtos_2021 = make_regex(collection, "/202[1-9]")
    df_produtos_2021 = create_dataframe(lista_produtos_2021)
    df_produtos_2021 = format_date(df_produtos_2021)
    print(df_produtos_2021.head())
    
   
 
    #salvar dataframe em csv
    print(save_csv(df_produtos_2021, "/root/Documentos/pipeline-python-mongo-mysql/data/produtos_2021.csv"))
    print(save_csv(df_livros, "/root/Documentos/pipeline-python-mongo-mysql/data/livros.csv"))