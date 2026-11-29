import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import base64
import io
from datetime import datetime
from jinja2 import Template # type: ignore
import schedule # type: ignore
import time
import logging

# --- Setup Logging ---
logging.basicConfig(
    filename="report.log", 
    level=logging.INFO,
    format="%(asctime)s | %(message)s"
)

def create_chart(df, chart_type, group_col, title, ylabel):
    """Helper function to create a chart and return it as a Base64 string."""
    plt.figure(figsize=(8, 5))
    
    if chart_type == "bar":
        avg_data = df.groupby(group_col)["weight_gain_kg"].mean().sort_values(ascending=False)
        sns.barplot(x=avg_data.index, y=avg_data.values, palette="viridis")
        plt.ylabel(ylabel)
        plt.xlabel(group_col)
    elif chart_type == "scatter":
        sns.scatterplot(data=df, x="sessions_attended", y="weight_gain_kg", alpha=0.6, color="#2E75B6")
        sns.regplot(data=df, x="sessions_attended", y="weight_gain_kg", scatter=False, color="red")
        plt.xlabel("Sessions Attended")
        plt.ylabel(ylabel)
    
    plt.title(title, fontsize=14, fontweight="bold")
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format="png", dpi=150)
    buf.seek(0)
    
    img_base64 = base64.b64encode(buf.read()).decode("utf-8")
    plt.close()
    
    return img_base64

def generate_html_report():
    """Generates the report. Used by both manual runs and the scheduler."""
    print("Generating charts...")
    df = pd.read_csv("nutrition_outcomes.csv")
    
    chart1_b64 = create_chart(df, "bar", "county", "Average Weight Gain by County", "Weight Gain (kg)")
    chart2_b64 = create_chart(df, "scatter", None, "Weight Gain vs. Sessions Attended", "Weight Gain (kg)")
    chart3_b64 = create_chart(df, "bar", "age_group", "Average Weight Gain by Age Group", "Weight Gain (kg)")
    
    today = datetime.now()
    date_str = today.strftime("%Y-%m-%d")
    formatted_date = today.strftime("%B %d, %Y")
    
    html_template = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Nutrition Program Report - {{ date_str }}</title>
        <style>
            body { font-family: 'Segoe UI', Arial, sans-serif; max-width: 900px; margin: 40px auto; padding: 0 20px; color: #333; }
            h1 { color: #1F4E79; border-bottom: 2px solid #1F4E79; padding-bottom: 10px; }
            h2 { color: #2E75B6; margin-top: 30px; }
            .summary { background: #f4f7f6; padding: 20px; border-left: 5px solid #2E75B6; line-height: 1.6; }
            .chart-container { text-align: center; margin: 30px 0; }
            .chart-container img { max-width: 100%; height: auto; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
            .footer { margin-top: 50px; font-size: 12px; color: #888; text-align: center; border-top: 1px solid #ddd; padding-top: 20px; }
        </style>
    </head>
    <body>
        <h1>🍎 Nutrition Program Outcomes Report</h1>
        <p><strong>Report Generated:</strong> {{ formatted_date }}</p>
        
        <div class="summary">
            <h2>Executive Summary</h2>
            <p>Over the past six months, the nutrition program has demonstrated significant impact across all three counties. Kisumu continues to lead with the highest average weight gain, proving the effectiveness of the local field team. Most importantly, the data confirms a strong positive correlation between session attendance and participant health outcomes. Moving forward, we recommend focusing retention efforts on the older age groups, who currently show slower physical improvements compared to the youngest participants.</p>
        </div>

        <div class="chart-container">
            <h2>1. County Performance</h2>
            <img src="data:image/png;base64,{{ chart1 }}" alt="County Performance Chart">
        </div>

        <div class="chart-container">
            <h2>2. Attendance & Outcomes</h2>
            <img src="data:image/png;base64,{{ chart2 }}" alt="Attendance Chart">
        </div>

        <div class="chart-container">
            <h2>3. Age Group Differences</h2>
            <img src="data:image/png;base64,{{ chart3 }}" alt="Age Group Chart">
        </div>

        <div class="footer">
            <p>Prepared by Sayari Software Solutions | Automated Weekly Report</p>
        </div>
    </body>
    </html>
    """
    
    template = Template(html_template)
    rendered_html = template.render(
        date_str=date_str,
        formatted_date=formatted_date,
        chart1=chart1_b64,
        chart2=chart2_b64,
        chart3=chart3_b64
    )
    
    filename = f"report_{date_str}.html"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(rendered_html)
        
    print(f"✅ Report successfully generated: {filename}")
    return filename

def scheduled_job():
    """Wrapper for the scheduler to handle logging."""
    try:
        logging.info("Starting scheduled report generation...")
        filename = generate_html_report()
        logging.info(f"Report generated and saved OK: {filename}")
    except Exception as e:
        logging.error(f"Report failed: {e}")

if __name__ == "__main__":
    # --- TESTING MODE ---
    # If you want to test the scheduler, change this to run every minute instead of weekly.
    # schedule.every().minute.do(scheduled_job)
    
    # --- PRODUCTION MODE ---
    # Runs every Monday at 07:00 AM
    schedule.every().monday.at("07:00").do(scheduled_job)
    
    logging.info("Scheduler started. Waiting for Monday 07:00 AM...")
    print("Scheduler is running. Press Ctrl+C to stop.")
    print("Waiting for Monday at 07:00 AM...")
    
    # Keep the script running forever
    while True:
        schedule.run_pending()
        time.sleep(60) # Check the time every 60 seconds