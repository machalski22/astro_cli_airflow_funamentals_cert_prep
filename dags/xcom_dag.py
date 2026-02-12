from airflow.sdk import dag, task

@dag()
def xcom_dag():

    @task
    def task_a():
        val = {
            "val_1": 42,
            "val_2": 5,
        }
        return val

    @task
    def task_b(val: dict):
        print(val)

    val = task_a()
    task_b(val)

xcom_dag()