from airflow.sdk import dag, task
from datetime import datetime
import random

@dag(
    schedule="@daily",
    start_date=datetime(2025, 1, 1)
)
def dynamic_task_dag():

    @task
    def get_files():
        return [f"file_{nb}" for nb in range(random.randint(2, 6))]

    @task
    def download_files(folder: str, file: str):
        return f"ls {folder}/{file}; exit 0"

    files = download_files.partial(folder='/usr/local').expand(file=get_files())

    @task.bash
    def ls_files(files: str):
        return files

    ls_files.expand(files=files)

dynamic_task_dag()