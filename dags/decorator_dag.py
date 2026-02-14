from airflow.sdk import dag, task
from datetime import datetime

@dag(
    schedule="@daily",
    start_date=datetime(2025, 1, 1),
    tags=["decorator"],
)
def decorator_dag():

    @task(retries=3)
    def start(ti=None, ds=None):
        return "success"

    @task.branch
    def choose_task(next_task: str):
        return next_task

    @task
    def success():
        print("success")

    @task
    def fail():
        print("fail")

    choose_task(start()) >> [success(), fail()]

decorator_dag()