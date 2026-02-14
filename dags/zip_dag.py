from airflow.sdk import dag, task
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime

@dag(
    schedule="@once",
    start_date=datetime(2025, 1, 1),
    tags=["zip"],
)
def zip_dag():

    @task
    def get_path():
        return ['/usr/local/', '/bin/test/', '/home/me/']

    get_filenames = PythonOperator(
        task_id='get_filenames',
        python_callable=lambda: ['file_a', 'file_b', 'file_c']
    )

    @task
    def get_extensions():
        return ['.txt', '.zip', '.parquet']

    download = PythonOperator(
        task_id='download',
        python_callable=lambda file_a, file_b, file_c: print(f'{file_a} {file_b} {file_c}'),
        op_args=get_path().zip(get_filenames.output, get_extensions())
    )

zip_dag()