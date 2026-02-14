from airflow.sdk import dag, task
from datetime import datetime


@dag(
    dag_id=f"process_file_b",
    schedule="@daily",
    start_date=datetime(2025, 1, 1),
    tags=["dynamic"],
)
def process_file_b():

    @task
    def extract(filename):
        return filename

    @task
    def process(filename):
        return filename

    @task
    def send_email(filename):
        print(filename)
        return filename

    send_email(process(extract("file_b.csv")))

process_file_b()