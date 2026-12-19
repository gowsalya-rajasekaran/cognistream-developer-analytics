
import pendulum

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator


PROJECT_ROOT = (
    "/mnt/c/Users/HP/OneDrive/Documents/"
    "cognistream-developer-analytics"
)

with DAG(
    dag_id="cognistream_daily_ingestion",
    description="Daily extraction of GitHub, Slack, and IDE activity",
    schedule="0 0 * * *",
    start_date=pendulum.datetime(2026, 12, 18, tz="Asia/Kolkata"),
    catchup=False,
    tags=["cognistream", "data-ingestion"],
) as dag:

    extract_github = BashOperator(
        task_id="extract_github_activity",
        bash_command=f"python {PROJECT_ROOT}/ingestion/github_extractor.py",
    )

    extract_slack = BashOperator(
        task_id="extract_slack_activity",
        bash_command=f"python {PROJECT_ROOT}/ingestion/slack_extractor.py",
    )

    extract_ide = BashOperator(
        task_id="extract_ide_activity",
        bash_command=f"python {PROJECT_ROOT}/ingestion/ide_extractor.py",
    )

    # Run the three extraction tasks independently.
    [extract_github, extract_slack, extract_ide]
