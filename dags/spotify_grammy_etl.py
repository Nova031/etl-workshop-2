from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys

# Agregar carpeta scripts al PATH de Python
sys.path.append("/opt/airflow/scripts")

from extract import extract_spotify, extract_grammy
from transform import clean_spotify, clean_grammy, merge_data
from load import save_csv

# Variables globales para pasar datos entre tareas
spotify_df = None
grammy_df = None
merged_df = None


def extract_task():
    global spotify_df, grammy_df

    spotify_df = extract_spotify()
    grammy_df = extract_grammy()

    print("Datos extraídos")


def transform_task():
    global spotify_df, grammy_df, merged_df

    spotify_df = clean_spotify(spotify_df)
    grammy_df = clean_grammy(grammy_df)

    merged_df = merge_data(
        spotify_df,
        grammy_df
    )

    print("Datos transformados")


def load_task():
    global merged_df

    save_csv(merged_df)

    print("Datos cargados")


with DAG(
    dag_id="spotify_grammy_etl",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["spotify", "grammy", "etl"]
) as dag:

    extract = PythonOperator(
        task_id="extract",
        python_callable=extract_task
    )

    transform = PythonOperator(
        task_id="transform",
        python_callable=transform_task
    )

    load = PythonOperator(
        task_id="load",
        python_callable=load_task
    )

    extract >> transform >> load