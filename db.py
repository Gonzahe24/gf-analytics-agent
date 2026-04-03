import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )


def execute_query(sql: str) -> list[dict]:
    """Ejecuta una query SELECT y devuelve lista de dicts."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql)
            columns = [desc[0] for desc in cur.description]
            rows = cur.fetchall()
            return [dict(zip(columns, row)) for row in rows]
    finally:
        conn.close()


def get_table_schemas() -> str:
    """Obtiene el esquema de todas las tablas para darle contexto a Claude."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT table_name, column_name, data_type
                FROM information_schema.columns
                WHERE table_schema = 'public'
                ORDER BY table_name, ordinal_position
            """)
            rows = cur.fetchall()

            schemas = {}
            for table, column, dtype in rows:
                if table not in schemas:
                    schemas[table] = []
                schemas[table].append(f"  {column} ({dtype})")

            result = []
            for table, columns in schemas.items():
                result.append(f"TABLE {table}:")
                result.extend(columns)
                result.append("")
            return "\n".join(result)
    finally:
        conn.close()
