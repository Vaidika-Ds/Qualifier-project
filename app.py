import os
import requests
import json
import logging
from threading import Thread
from flask import Flask, render_template_string

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)

# SQL Query Solved
SQL_QUERY = """SELECT 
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
    e.EMP_ID DESC;"""

# Store results in memory
automation_status = {
    "status": "Starting",
    "name": "Vaidika Dodiya",
    "regNo": "0827CD231074",
    "email": "vaidikadodiya231036@acropolis.in",
    "webhook_url": None,
    "accessToken": None,
    "submission_status": None,
    "submission_response": None,
    "error": None
}

def run_automation():
    global automation_status
    logger.info("Starting automation flow...")
    automation_status["status"] = "Generating Webhook"
    
    # 1. Generate Webhook
    gen_url = "https://bfhldevapigw.healthrx.co.in/hiring/generateWebhook/PYTHON"
    payload = {
        "name": automation_status["name"],
        "regNo": automation_status["regNo"],
        "email": automation_status["email"]
    }
    
    try:
        logger.info(f"Sending POST to {gen_url}")
        res = requests.post(gen_url, json=payload, headers={"Content-Type": "application/json"})
        if res.status_code != 200:
            raise Exception(f"Failed to generate webhook: {res.status_code} - {res.text}")
        
        data = res.json()
        automation_status["webhook_url"] = data.get("webhook")
        automation_status["accessToken"] = data.get("accessToken")
        logger.info("Webhook generated successfully.")
        
        # 2. Submit Final Query
        submit_url = automation_status["webhook_url"] or "https://bfhldevapigw.healthrx.co.in/hiring/testWebhook/PYTHON"
        submit_payload = {
            "finalQuery": SQL_QUERY
        }
        submit_headers = {
            "Authorization": automation_status["accessToken"],
            "Content-Type": "application/json"
        }
        
        logger.info(f"Sending POST to {submit_url}")
        sub_res = requests.post(submit_url, json=submit_payload, headers=submit_headers)
        
        automation_status["submission_status"] = sub_res.status_code
        automation_status["submission_response"] = sub_res.json()
        
        if sub_res.status_code == 200:
            automation_status["status"] = "Completed Successfully"
            logger.info("SQL Query submitted and verified successfully.")
        else:
            automation_status["status"] = "Submission Failed"
            logger.error(f"Submission failed: {sub_res.status_code} - {sub_res.text}")
            
    except Exception as e:
        logger.error(f"Error in automation: {e}")
        automation_status["status"] = "Error"
        automation_status["error"] = str(e)

# Run automation immediately in a background thread on startup
Thread(target=run_automation).start()

# HTML Dashboard Template (Premium aesthetics, Dark Mode, Glassmorphism)
DASHBOARD_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SQL Automation Dashboard</title>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-color: #0d1117;
            --card-bg: rgba(22, 27, 34, 0.7);
            --border-color: rgba(48, 54, 61, 0.6);
            --accent-color: #58a6ff;
            --success-color: #2ea44f;
            --error-color: #f85149;
            --text-color: #c9d1d9;
            --text-muted: #8b949e;
        }
        
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        
        body {
            font-family: 'Plus Jakarta Sans', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 20px;
            overflow-x: hidden;
            background-image: radial-gradient(circle at 10% 20%, rgba(90, 120, 250, 0.05) 0%, transparent 40%),
                              radial-gradient(circle at 90% 80%, rgba(46, 164, 79, 0.05) 0%, transparent 40%);
        }
        
        .container {
            width: 100%;
            max-width: 800px;
            backdrop-filter: blur(12px);
            background: var(--card-bg);
            border: 1px solid var(--border-color);
            border-radius: 16px;
            padding: 40px;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        }
        
        header {
            text-align: center;
            margin-bottom: 30px;
        }
        
        h1 {
            font-size: 2.2rem;
            font-weight: 700;
            margin-bottom: 10px;
            background: linear-gradient(45deg, var(--accent-color), #bc8cff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        .subtitle {
            font-size: 1rem;
            color: var(--text-muted);
        }
        
        .status-badge {
            display: inline-block;
            padding: 6px 16px;
            border-radius: 50px;
            font-weight: 600;
            font-size: 0.9rem;
            margin-top: 15px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        .status-completed {
            background-color: rgba(46, 164, 79, 0.15);
            color: var(--success-color);
            border: 1px solid rgba(46, 164, 79, 0.3);
        }
        
        .status-failed, .status-error {
            background-color: rgba(248, 81, 73, 0.15);
            color: var(--error-color);
            border: 1px solid rgba(248, 81, 73, 0.3);
        }
        
        .status-running, .status-starting {
            background-color: rgba(88, 166, 255, 0.15);
            color: var(--accent-color);
            border: 1px solid rgba(88, 166, 255, 0.3);
            animation: pulse 2s infinite;
        }

        @keyframes pulse {
            0% { opacity: 0.6; }
            50% { opacity: 1; }
            100% { opacity: 0.6; }
        }
        
        .section-title {
            font-size: 1.2rem;
            font-weight: 600;
            margin: 25px 0 12px 0;
            border-left: 3px solid var(--accent-color);
            padding-left: 10px;
            color: #ffffff;
        }
        
        .info-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
        }
        
        .info-card {
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid var(--border-color);
            padding: 15px;
            border-radius: 8px;
        }
        
        .label {
            font-size: 0.8rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 5px;
        }
        
        .value {
            font-weight: 500;
            font-size: 1rem;
            word-break: break-all;
        }
        
        pre {
            background: #161b22;
            border: 1px solid var(--border-color);
            padding: 15px;
            border-radius: 8px;
            font-family: 'Courier New', Courier, monospace;
            font-size: 0.9rem;
            overflow-x: auto;
            color: #e6edf3;
            margin-top: 10px;
            line-height: 1.4;
        }
        
        .btn {
            display: block;
            width: 100%;
            text-align: center;
            background: linear-gradient(135deg, var(--accent-color) 0%, #1f6feb 100%);
            color: #ffffff;
            border: none;
            padding: 12px;
            border-radius: 8px;
            font-weight: 600;
            cursor: pointer;
            margin-top: 30px;
            text-decoration: none;
            transition: opacity 0.2s;
        }
        
        .btn:hover {
            opacity: 0.9;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>SQL Webhook Automation</h1>
            <p class="subtitle">Qualifier Project Run Details</p>
            <div class="status-badge 
                {% if status == 'Completed Successfully' %}status-completed
                {% elif status in ['Error', 'Submission Failed'] %}status-error
                {% else %}status-running{% endif %}">
                {{ status }}
            </div>
        </header>
        
        <div class="section-title">Registration Profile</div>
        <div class="info-grid">
            <div class="info-card">
                <div class="label">Name</div>
                <div class="value">{{ name }}</div>
            </div>
            <div class="info-card">
                <div class="label">Registration No</div>
                <div class="value">{{ regNo }}</div>
            </div>
            <div class="info-card" style="grid-column: span 2;">
                <div class="label">Email Address</div>
                <div class="value">{{ email }}</div>
            </div>
        </div>
        
        <div class="section-title">Response Credentials</div>
        <div class="info-grid">
            <div class="info-card" style="grid-column: span 2;">
                <div class="label">Webhook URL</div>
                <div class="value">{{ webhook_url or 'Pending...' }}</div>
            </div>
            <div class="info-card" style="grid-column: span 2;">
                <div class="label">Access Token</div>
                <div class="value" style="font-family: monospace; font-size: 0.85rem;">{{ accessToken or 'Pending...' }}</div>
            </div>
        </div>
        
        {% if error %}
        <div class="section-title" style="color: var(--error-color);">Error Details</div>
        <pre style="border-color: rgba(248, 81, 73, 0.4); color: var(--error-color);">{{ error }}</pre>
        {% endif %}
        
        {% if submission_response %}
        <div class="section-title">Submission Response</div>
        <pre>{{ submission_response | tojson(indent=2) }}</pre>
        {% endif %}

        <div class="section-title">SQL Query Solution</div>
        <pre>{{ sql_query }}</pre>
        
        <a href="/" class="btn">Refresh Dashboard Status</a>
    </div>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(
        DASHBOARD_TEMPLATE,
        status=automation_status["status"],
        name=automation_status["name"],
        regNo=automation_status["regNo"],
        email=automation_status["email"],
        webhook_url=automation_status["webhook_url"],
        accessToken=automation_status["accessToken"],
        submission_response=automation_status["submission_response"],
        error=automation_status["error"],
        sql_query=SQL_QUERY
    )

if __name__ == "__main__":
    # Standard serverless or hosted app config - binds to PORT environment variable
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
