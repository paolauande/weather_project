import sqlite3
from datetime import datetime

def save_to_db(**kwargs):
    ti = kwargs['ti']
    data = ti.xcom_pull(task_ids="extract_weather_data")
    if data:
        conn = sqlite3.connect("weather.db")
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS weather (
                city TEXT,
                temperature REAL,
                humidity INTEGER,
                timestamp TEXT
            )
        ''')
        cursor.execute('''
            INSERT INTO weather (city, temperature, humidity, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (data['name'], data['main']['temp'], data['main']['humidity'], datetime.now()))
        conn.commit()
        conn.close()
