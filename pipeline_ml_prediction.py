import pandas as pd
import datetime
import sqlite3
import requests
import sys
import os
from loguru import logger
from bot.bot_prediction import Bot


def conectar_db():
    try:
        conn = sqlite3.connect(r"C:\Users\kelve\Downloads\OLIST.db")
        logger.info("Conectado com sucesso!")
        return conn
    except sqlite3.Error as e:
        logger.error(f"Erro ao conectar ao banco: {e}")
        sys.exit(1)
def obter_dados(conn):
    try:
        query = "SELECT * FROM order_payments limit 10"
        df = pd.read_sql_query(query, conn)
        logger.info("Dados obtidos com sucesso!")
        return df
    except sqlite3.Error as e:
        logger.error(f"Erro ao obter dados: {e}")
        sys.exit(1)
def analise_dados_ai(df):
    try:
        bot = Bot()
        data_str = df.to_string()
        prediction = bot.invoke(data=data_str)
        logger.info(f"Predição obtida: {prediction}")
    except Exception as e:
        logger.error(f"Erro na análise de dados: {e}")
        sys.exit(1)


if __name__ == "__main__":
    conn = conectar_db()
    df = obter_dados(conn)
    analise_dados_ai(df)