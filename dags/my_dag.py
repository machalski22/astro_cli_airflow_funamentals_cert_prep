from airflow.sdk import dag, task
from datetime import datetime

@dag(
    schedule="@daily",
    start_date=datetime(2026, 2, 11),
    description="This is test dag description",
    tags=["test", "team_a", "source_a"],
    max_consecutive_failed_dag_runs=3,
)
def my_dag():

    @task
    def task_a():
        print("Hello from task A")

    @task
    def task_b():
        print("Hello from task B")

    @task
    def task_c():
        print("Hello from task C")

    @task
    def task_d():
        print("Hello from task D")

    task_a() >> [task_b(), task_c()] >> task_d()

my_dag()
