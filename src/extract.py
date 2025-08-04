from airflow.decorators import task
from airflow.providers.http.hooks.http import HttpHook
import logging

@task(task_id="extract_weather_data")
def extract_weather_data():
    hook = HttpHook(method='GET', http_conn_id='openweathermap')
    api_key = hook.get_connection('openweathermap').extra_dejson.get('api_key')

    params = {
        'q': 'São Luís,BR',
        'units': 'metric',
        'appid': api_key
    }

    try:
        response = hook.run(endpoint='/data/2.5/weather', data=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        logging.error(f"Falha na requisição: {str(e)}")
        raise
