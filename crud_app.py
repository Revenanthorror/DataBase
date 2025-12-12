import psycopg2
from psycopg2.extras import RealDictCursor

DB_CONFIG = {
    'dbname': 'crud_app_db',
    'user': 'postgres',
    'password': '',
    'host': 'localhost',
    'port': '5432'
}

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

def create(name: str, email: str):
    "Добавляет новую запись в таблицу records."
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO records (name, email) VALUES (%s, %s)",
                (name, email)
            )
            conn.commit()

def read_all():
    "Возвращает все записи в виде списка словарей."
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT * FROM records")
            return [dict(row) for row in cur.fetchall()]

def update(record_id: int, fields: dict):
    "Обновляет указанные поля у записи с заданным id."
    if not fields:
        return
    set_clause = ', '.join(f"{key} = %s" for key in fields.keys())
    values = list(fields.values()) + [record_id]
    query = f"UPDATE records SET {set_clause} WHERE id = %s"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, values)
            conn.commit()

def delete(record_id: int):
    "Удаляет запись по id."
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM records WHERE id = %s", (record_id,))
            conn.commit()