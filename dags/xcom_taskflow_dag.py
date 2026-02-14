from airflow.sdk import dag, task

@dag()
def xcom_taskflow_dag():

    @task
    def t1():
        return 42

    @task(do_xcom_push=False)
    def t2(value: int) -> dict[str, int]:
        print(value)
        return {'my_val': value, 'my_second_val': 56}

    @task
    def t3(incoming_dict: dict[str, int]):
        print(incoming_dict)

    t3(t2(t1()))

xcom_taskflow_dag()