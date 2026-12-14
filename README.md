
# CogniStream: Developer Flow-State & Cognitive Load Analytics

## Project Overview

CogniStream is a developer analytics platform designed to understand developer workflow patterns, identify interruptions, and analyze uninterrupted coding sessions.

The platform processes developer activity events to identify flow-state periods and context-switching patterns.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Workflow Orchestration | Apache Airflow |
| Analytical Database | ClickHouse |
| Data Processing | Polars |
| Frontend | React |
| Dashboard Components | Tremor.js |
| Backend API | FastAPI |
| Version Control | Git & GitHub |
| Development Environment | Visual Studio Code |

## Data Sources

- GitHub activity
- Slack activity
- Jira activity
- VSCode Activity Watch

## Project Roadmap

### Week 1 – Data Engineering Foundations
- Create Python extraction scripts for mock developer activity data.
- Set up the Airflow workflow.
- Initialize the React frontend.
- Configure Tremor.js.

### Week 2 – Data Processing & Storage
- Set up ClickHouse.
- Process JSON event data using Polars.
- Load processed events into ClickHouse.
- Create baseline dashboard metrics.

### Week 3 – Flow-State Analytics
- Identify uninterrupted flow-state blocks.
- Analyze context-switching patterns.
- Develop analytics for interruption triggers.

### Week 4 – Backend Integration & Final Dashboard
- Develop backend APIs using FastAPI.
- Connect the backend with ClickHouse.
- Integrate APIs with the React dashboard.
- Polish and validate the final dashboard.

## Project Structure

```text
cognistream-developer-analytics/
├── data/
│   └── raw/
├── ingestion/
├── airflow/
│   └── dags/
├── processing/
├── database/
├── frontend/
├── backend/
├── docs/
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

## Project Goal

To analyze developer workflow activity and provide insights into uninterrupted work sessions, interruptions, and context-switching patterns.

*Note: Cognitive load and flow-state indicators are estimates derived from observable activity, not direct measurements of a developer's mental state.*
