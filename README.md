# SQL Webhook Automation Qualifier Project

A production-ready Python automation application that automates the generation of a hiring test webhook, reads a SQL challenge, solves it, and submits the SQL query back for evaluation. It includes a beautiful web dashboard indicating the run details in real-time.

## Features

- **Automated Startup Execution**: The entire registration, parsing, and submission flow runs automatically when the application starts.
- **Robust Verification**: Automatically solves the SQL challenge and submits it to the API Gateway.
- **Glassmorphism Web Dashboard**: A web dashboard built using Flask with a modern design to display credentials and status of the task execution.
- **Environment Aware**: Configurable port binding via `PORT` environment variables to support deployment on cloud platforms like Render, Heroku, or railway.app.

## Solved SQL Problem

### Problem Statement
Calculate the number of employees who are younger than each employee, grouped by their respective departments. For each employee, return the count of employees in the same department whose age is less than theirs (equivalent to counting other employees in the same department whose `DOB` is strictly greater than the current employee's `DOB`).

**Required Output Columns:**
`EMP_ID`, `FIRST_NAME`, `LAST_NAME`, `DEPARTMENT_NAME`, `YOUNGER_EMPLOYEES_COUNT`

**Sorting:**
Ordered by `EMP_ID` in descending order.

### Query Solution
```sql
SELECT 
    e.EMP_ID,
    e.FIRST_NAME,
    e.LAST_NAME,
    d.DEPARTMENT_NAME,
    (
        SELECT COUNT(*)
        FROM EMPLOYEE e2
        WHERE e2.DEPARTMENT = e.DEPARTMENT
          AND e2.DOB > e.DOB
    ) AS YOUNGER_EMPLOYEES_COUNT
FROM 
    EMPLOYEE e
JOIN 
    DEPARTMENT d ON e.DEPARTMENT = d.DEPARTMENT_ID
ORDER BY 
    e.EMP_ID DESC;
```

---

## Setup & Running Locally

### Prerequisites
- Python 3.9 or higher

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Vaidika-Ds/Qualifier-project.git
   cd Qualifier-project
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. View the dashboard locally at `http://localhost:8080` (or the port defined by `PORT`).

---

## Configuration Variables
The application supports standard configuration through environment variables:
- `PORT`: Define custom binding port (default: `8080`).
