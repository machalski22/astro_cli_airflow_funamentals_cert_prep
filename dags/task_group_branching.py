from airflow.sdk import chain, dag, task, task_group

@dag
def task_group_branching():

    @task.branch
    def upstream_task():
        return "my_task_group"

    @task_group
    def my_task_group():

        @task
        def t1():
            return "hi"

        t1()

        @task
        def t2():
            return "hi"

        t2()

    @task
    def outside_task():
        return "hi"

    chain(upstream_task(), [my_task_group(), outside_task()])

task_group_branching()