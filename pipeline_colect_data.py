import pandas as pd
import datetime
import sqlite3
import requests
import sys
from loguru import logger

CONFIG = {
    'api_url': "https://jsonplaceholder.typicode.com/photos",
    'headers': {
        'User-Agent': 'Mozilla/5.0'
    }
}

def conectar_db():
    try:
        conn = sqlite3.connect(r"C:\Users\kelve\Downloads\OLIST.db")
        logger.info("Conectado com sucesso!")
        return conn
    except sqlite3.Error as e:
        logger.error(f"Erro ao conectar ao banco: {e}")
        sys.exit(1)

def extract_api():
    try:
        response = requests.get(CONFIG['api_url'], headers=CONFIG['headers'])
        response.raise_for_status()
        logger.info("Dados obtidos da API")
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error(f"Erro na API: {e}")
        sys.exit(1)

def transform(data):
    try:
        return pd.DataFrame(data)
    except Exception as e:
        logger.error(f"Erro no DataFrame: {e}")
        sys.exit(1)

def load(df, conn):
    try:
        df.to_sql("album", conn, if_exists="replace", index=False)

        filename = f"dados-{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.xlsx"
        df.to_excel(filename, index=False)

        logger.info("Dados salvos com sucesso")
    except Exception as e:
        logger.error(f"Erro no load: {e}")
        sys.exit(1)

if __name__ == "__main__":
    conn = conectar_db()
    data = extract_api()
    df = transform(data)
    load(df, conn)
    conn.close()