from airflow.sdk import dag, task
from datetime import datetime

def days_to_now(data_interval_start, starting_date):
    return (data_interval_start - starting_date).days

@dag(
    schedule="@daily",
    start_date=datetime(2025, 1, 1),
    tags=["templating"],
    template_searchpath=["include"],
    user_defined_macros={'days_to_now': days_to_now},
)
def templating_dag():

    @task.bash
    def bash_run_day():
        return "scripts/script.sh"

    @task.bash
    def bash_run_days_to_now():
        return "echo Days since {{ dag.start_date }} is {{ days_to_now(data_interval_start, dag.start_date) }}"

    bash_run_day() >> bash_run_days_to_now()

templating_dag()