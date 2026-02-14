from airflow.sdk import dag, task
from datetime import datetime


def create_dag(filename):
    @dag(
        dag_id=f"process_{filename}",
        schedule="@daily",
        start_date=datetime(2025, 1, 1),
        tags=["dynamic"],
    )
    def single_method_dynamic_dag():

        @task
        def extract():
            return filename

        @task
        def process(filename):
            return filename

        @task
        def send_email(filename):
            print(filename)
            return filename

        send_email(process(extract()))

    return single_method_dynamic_dag()

for file in ("fileA.csv", "fileB.csv", "fileC.csv", "fileD.csv"):
    globals()[f"dag_{file}"] = create_dag(file)