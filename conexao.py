import os

import psycopg2
from dotenv import load_dotenv


load_dotenv()


def abrir_conexao():
    url = os.getenv("DATABASE_URL")
    if not url or not url.strip():
        raise psycopg2.OperationalError("DATABASE_URL não configurada.")
    return psycopg2.connect(url, connect_timeout=5)
