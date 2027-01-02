# CogniStream

## Developer Flow-State & Cognitive Load Analytics

### Project Overview
CogniStream is a developer analytics platform designed to analyze developer activities, identify interruptions, and understand cognitive flow states.

### Project Objective
To analyze developer activities and provide useful insights into productivity, interruptions, and focused working patterns.

### Technology Stack
- Python
- React.js
- Apache Airflow
- FastAPI
- Tremor.js
- ClickHouse
- Polars

### Main Modules
1. API Data Ingestion
2. Data Processing
3. Flow-State Analytics
4. Context-Switching Analysis
5. Developer Analytics Dashboard

### Project Goal
To identify factors that interrupt developers' focused work and provide useful analytics to improve developer productivity.


## Day 5 - Developer Activity Analysis

- Loaded feature-engineered developer activity data.
- Counted total developer activities.
- Analyzed activity types using Counter.
- Calculated activity distribution percentages.
- Analyzed source-wise activity counts.
- Generated activity analysis report.
- Saved results in data/processed/activity_analysis.json.

## Day 6 - Developer Productivity Metrics

- Loaded ActivityWatch developer activity data.
- Calculated activity-wise time.
- Calculated coding time.
- Calculated research time.
- Calculated debugging time.
- Calculated total focus time.
- Calculated productivity score.
- Generated productivity report.
- Saved results in data/processed/productivity_report.json.

## Day 7 - Developer Focus and Distraction Analysis

- Loaded ActivityWatch developer activity data.
- Identified focus activities.
- Identified distraction activities.
- Calculated total focus time.
- Calculated total distraction time.
- Calculated focus percentage.
- Calculated distraction percentage.
- Generated focus analysis report.
- Saved results in data/processed/focus_analysis.json.
## Day 8 - ClickHouse Database Integration

- Installed and configured ClickHouse using Docker.
- Created the CogniStream database.
- Created the developer_activities table.
- Connected Python with ClickHouse using clickhouse-connect.
- Loaded feature-engineered developer activity data.
- Inserted 9 developer activity records into ClickHouse.
- Verified database records using SQL queries.
- Stored database credentials securely using environment variables and a .env file.
- Updated Python scripts for database connection and data insertion.

**Outcome:** Successfully integrated ClickHouse with the CogniStream Python backend and stored developer activity data in the database.

## Day 9 - ClickHouse Data Analysis

- Started the ClickHouse Docker container.
- Retrieved developer activity records from ClickHouse.
- Performed activity-wise analysis using SQL.
- Performed source-wise analysis for GitHub, Slack and ActivityWatch.
- Performed hour-wise developer activity analysis.
- Connected Python with ClickHouse for automated analysis.
- Generated activity analysis results using Python.
- Saved the analysis report as clickhouse_analysis.json.
- Verified the generated JSON report.

**Outcome:** Successfully performed SQL and Python-based analysis on developer activity data and generated a JSON analysis report.

## Day 10 - FastAPI Backend Development

- Installed FastAPI and Uvicorn.
- Created the FastAPI application in backend/api/main.py.
- Built the home and status API endpoints.
- Connected FastAPI with the ClickHouse database.
- Created an API to retrieve developer activity records.
- Developed productivity and focus analysis endpoints.
- Tested all API endpoints using Swagger UI.
- Successfully retrieved developer activity data through FastAPI.

**Outcome:** Successfully developed a FastAPI backend connected to ClickHouse for retrieving and analyzing developer activity data.

## Day 11 - React Frontend Development

- Installed Node.js and npm.
- Created a React application using Vite.
- Designed a modern developer analytics dashboard.
- Styled the dashboard using CSS.
- Configured CORS in the FastAPI backend.
- Recreated the Python virtual environment using Python 3.11.2.
- Connected the React frontend with FastAPI.
- Retrieved developer activity data from ClickHouse through API endpoints.
- Displayed 9 developer activity records on the dashboard.
- Integrated productivity and focus activity information.

**Outcome:** Successfully developed a React-based CogniStream dashboard connected to FastAPI and ClickHouse, displaying real developer activity data.

## Day 12 - Data Visualization Using Recharts

- Installed the Recharts library in the React frontend.
- Created an Activity Distribution Pie Chart.
- Developed a Source-wise Activity Bar Chart.
- Connected chart components with the FastAPI backend.
- Retrieved real developer activity data from ClickHouse.
- Displayed GitHub, Slack and ActivityWatch activity counts.
- Added responsive CSS styling for chart layouts.
- Tested and verified both charts in the dashboard.

**Outcome:** Successfully integrated interactive data visualizations into the CogniStream dashboard using Recharts and real developer activity data.