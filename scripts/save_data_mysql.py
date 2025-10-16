import pandas as pd
import os
from dotenv import load_dotenv
import mysql.connector

def connect_mysql():
    load_dotenv()
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USERNAME"),
        password=os.getenv("DB_PASSWORD"),
    )
    return connection

def create_cursor(connection):
    cursor = connection.cursor()
    return cursor

def create_database(cursor, db_name):
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
    return f"Database {db_name} created or already exists."

def show_databases(cursor):
    cursor.execute("SHOW DATABASES")
    databases = cursor.fetchall()
    return databases

def create_product_table(cursor, db_name, tb_name):
    cursor.execute(f"""CREATE TABLE IF NOT EXISTS {db_name}.{tb_name} (
        
               id VARCHAR(100),
               Produto VARCHAR(100),
               Categoria_Produto VARCHAR(100),
               Preco FLOAT(10,2),
               Frete FLOAT(10,2),
               Data_Compra DATE,
               Vendedor VARCHAR(100),
               Local_Compra VARCHAR(100),
               Avaliacao_Compra INT,
               Tipo_Pagamento VARCHAR(100),
               Qntd_Parcelas INT,
               Latitude FLOAT(10,2),
               Longitude FLOAT(10,2),
               
               PRIMARY KEY (id)
        )""")
    
def show_tables(cursor, db_name):
    cursor.execute(f"SHOW TABLES FROM {db_name}")
    tables = cursor.fetchall()
    return tables

def read_csv(path):
    df = pd.read_csv(path)
    return df

def add_product_data(connection, cursor, db_name, tb_name, df):
    for i, row in df.iterrows():
        sql = f"""INSERT INTO {db_name}.{tb_name} VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
        cursor.execute(sql, tuple(row))
    connection.commit()
    
    return f"{cursor.rowcount} registros inseridos na tabela {tb_name}."

def truncate_table(connection, cursor, db_name, tb_name):
    cursor.execute(f"TRUNCATE TABLE {db_name}.{tb_name}")
    connection.commit()
    return f"Tabela {tb_name} truncada."

if __name__ == "__main__":
    connection = connect_mysql()
    cursor = create_cursor(connection)
    print("Conexão bem sucedida!")

    # Truncar tabelas se já existirem
    print(truncate_table(connection, cursor, "produtos_db", "produtos_2021_tb"))
    print(truncate_table(connection, cursor, "produtos_db", "livros_tb"))

    # Criação do banco de dados e tabela
    create_database(cursor, "produtos_db")
    tabela_produtos_2021 = create_product_table(cursor, "produtos_db", "produtos_2021_tb")
    tabela_livros = create_product_table(cursor, "produtos_db", "livros_tb")
    print(show_databases(cursor))
    print(show_tables(cursor, "produtos_db"))
    
    # Leitura do arquivo CSV e inserção dos dados na tabela
    df_produtos_2021 = read_csv("/root/Documentos/pipeline-python-mongo-mysql/data/produtos_2021.csv")
    df_livros = read_csv("/root/Documentos/pipeline-python-mongo-mysql/data/livros.csv")

    # garantir inserção dos dados apenas uma vez
    print(add_product_data(connection, cursor, "produtos_db", "produtos_2021_tb", df_produtos_2021))
    print(add_product_data(connection, cursor, "produtos_db", "livros_tb", df_livros))