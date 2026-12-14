# LogSphere – Centralized Log Monitoring & Error Detection System

**Collect. Monitor. Detect. Resolve.**

## Project Overview

LogSphere is a web-based application developed to collect and monitor log records from multiple applications in one place.

For this project, we have created two sample applications: Employee-Management and Payment-Processing. Both applications generate different types of logs and send them to our central Flask backend. The received records are stored in an SQLite database and displayed on a dashboard.

The dashboard helps us view application activities, check different log levels and identify ERROR and CRITICAL events without checking each application separately.

## Live Project

**Live Application:** https://logsphere-monitoring.onrender.com/

**GitHub Repository:** https://github.com/NNandish07/LogSphere2026

## Project Screenshots

### 1. System Architecture

This diagram shows how the two source applications send logs to the Flask backend, how the records are stored in SQLite and how the dashboard displays the processed information.

![LogSphere System Architecture](screenshots/architecture.png)

### 2. Centralized Monitoring Dashboard

The dashboard displays the total number of collected logs, detected errors, warnings and recent application records.

![LogSphere Dashboard](screenshots/dashboard.png)

### 3. Log Monitoring

This section displays log records from both Employee-Management and Payment-Processing, including timestamps, severity levels and event messages.

![Log Monitoring Records](screenshots/log-records.png)

### 4. CSV Export

Collected log records can be downloaded as a CSV file for offline viewing and analysis.

![LogSphere CSV Export](screenshots/csv-export.png)

## Features

- Collects logs from multiple independent applications.
- Supports Employee-Management and Payment-Processing as log sources.
- Generates logs using Python Logging.
- Supports INFO, WARNING, ERROR and CRITICAL levels.
- Sends log records to the Flask API using HTTP POST requests.
- Stores collected records in an SQLite database.
- Identifies ERROR and CRITICAL records.
- Displays log statistics through a centralized dashboard.
- Provides search and severity-based filtering.
- Allows users to download log records in CSV format.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development and log generation |
| Flask | Backend framework and API |
| SQLite | Storing log records |
| Python Logging | Generating application logs |
| Requests | Sending logs to the API |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| JavaScript | Frontend functionality |
| Gunicorn | Running the Flask application |
| Render | Application deployment |

## How the Project Works

1. Two independent applications generate log records.
2. Python Logging creates events with different severity levels.
3. A custom logging handler converts the records into JSON format.
4. The applications send the records to the Flask API using HTTP POST requests.
5. The Flask API validates the received records.
6. Valid records are stored in the SQLite database.
7. The error detection module identifies ERROR and CRITICAL events.
8. The dashboard displays the collected logs and statistics.

## Project Modules

1. Log Generation and Collection
2. Log Transmission
3. Log Collection API
4. Database Management
5. Error Detection and Classification
6. Monitoring Dashboard
7. Search, Filtering and CSV Export

## Project Objective

The main objective of LogSphere is to make application log monitoring easier by collecting records from different sources into one platform. It helps users view application activities and identify important errors through a centralized dashboard.

## Team Members

| Name | Registration Number |
|---|---|
| N Nandish | 2023BIFT07AED040 |
| Harshith Gowda M | 2023BIFT07AED052 |

## Project Details

| Detail | Information |
|---|---|
| Project Name | LogSphere |
| Project Type | Group Micro Project |
| Team Size | 2 Members |
| Course | Winter Break through Activities |
| Institution | Alliance University, Bengaluru |
| Database | SQLite |
| Deployment | Render |

## Future Enhancements

- Add real-time notifications for critical errors.
- Introduce user authentication and role-based access.
- Add more detailed log analytics and visualizations.
- Support additional application sources.
- Integrate persistent cloud database storage.
- Improve the system for handling larger volumes of logs.

## Project Status

**Completed – Developed, deployed and tested.**

*Note: Employee-Management and Payment-Processing are demonstration applications created for this project. LogSphere currently demonstrates centralized application log collection and basic error detection.*
