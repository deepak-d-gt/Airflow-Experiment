# from datetime import datetime

# from airflow import DAG
# from airflow.operators.bash import BashOperator

# with DAG(
#     dag_id="dag name",
#     description="description name",
#     schedule= None #"30 9 * * *" or
#     start_date=datetime(2026,7,24),
# )as dag:


# t1 = BashOperator(
#     task_id="first task",
#     bash_command="echo hello first task",
# )

# t2 = BashOperator(
#     task_id="second task",
#     bash_command="echo hello second task",
# )



# t1 >> t2 


from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="dag_name",
    description="Description of the DAG",
    schedule=None,      # or schedule=None
    start_date=datetime(2026, 7, 24),
    catchup=False,
) as dag:

    t1 = BashOperator(
        task_id="first_task",
        bash_command="echo 'Hello First Task'",
    )

    t2 = BashOperator(
        task_id="second_task",
        bash_command="echo 'Hello Second Task'",
    )

    t1 >> t2