import os
from pathlib import Path
import psycopg2
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")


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


def get_table_list() -> str:
    """Obtiene solo la lista de tablas (para que Claude pida detalle si necesita)."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = 'public'
                ORDER BY table_name
            """)
            tables = [r[0] for r in cur.fetchall()]
            return ", ".join(tables)
    finally:
        conn.close()


def get_table_schema(table_name: str) -> str:
    """Obtiene el esquema de una tabla específica."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT column_name, data_type
                FROM information_schema.columns
                WHERE table_schema = 'public' AND table_name = %s
                ORDER BY ordinal_position
            """, (table_name,))
            rows = cur.fetchall()
            if not rows:
                return f"Tabla '{table_name}' no encontrada"
            lines = [f"TABLE {table_name}:"]
            for col, dtype in rows:
                lines.append(f"  {col} ({dtype})")
            return "\n".join(lines)
    finally:
        conn.close()
