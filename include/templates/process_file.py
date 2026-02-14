from airflow.sdk import dag, task
from datetime import datetime

@dag(
    dag_id=f"process_DAG_ID_HOLDER",
    schedule="SCHEDULE_INTERVAL_HOLDER",
    start_date=datetime(2025, 1, 1),
    tags=["dynamic"],
)
def process_DAG_ID_HOLDER():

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

    send_email(process(extract("INPUT_HOLDER")))

process_DAG_ID_HOLDER()