from airflow.sdk import dag
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime

@dag(
    schedule="@once",
    start_date=datetime(2025, 1, 1),
    tags=["map"],
)
def map_dag():

    start = PythonOperator(
        task_id="start",
        python_callable=lambda: ['/usr/folder_a/', '/usr/folder_b/', '/usr/folder_c/']
    )

    new_list = start.output.map(lambda path: path + 'data/')

    end = PythonOperator(
        task_id="end",
        python_callable=lambda new_list:([path for path in new_list]),
        op_args=[new_list]
    )

map_dag()