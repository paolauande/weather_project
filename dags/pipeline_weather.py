from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import pendulum

from src.extract import extract_weather_data
from src.process import process_data
from src.database import save_to_db

local_tz = pendulum.timezone("America/Sao_Paulo")

default_args = {
    'owner': 'airflow',
    'retries': 3,
    'retry_delay': timedelta(minutes=5),
    'start_date': datetime(2024, 1, 1, tzinfo=local_tz),
}

with DAG(
    dag_id="pipeline_weather",
    default_args=default_args,
    schedule="@daily",
    catchup=False,
    tags=["weather"],
) as dag:

    extract_task = extract_weather_data()

    process_task = PythonOperator(
        task_id="process_data",
        python_callable=process_data,
    )

    save_task = PythonOperator(
        task_id="save_to_db",
        python_callable=save_to_db,
    )

    extract_task >> process_task >> save_task
