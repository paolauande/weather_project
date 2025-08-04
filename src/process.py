import logging

def process_data(**kwargs):
    ti = kwargs['ti']
    data = ti.xcom_pull(task_ids="extract_weather_data")
    if data:
        logging.info(f"Umidade: {data['main']['humidity']}%")
