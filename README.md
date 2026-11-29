# NGO Automated Weekly Report Generator

A Python script that automatically generates a self-contained HTML report of nutrition program outcomes every Monday morning at 7:00 AM. 

The report is designed for a non-technical Program Director. It can be opened in any browser, printed, or emailed to donors without needing to send separate image files.

## Features
- **Self-Contained HTML:** All charts are converted to Base64 and embedded directly in the HTML file. You can email the single `.html` file and the charts will render perfectly.
- **Dated Filenames:** Every report is saved as `report_YYYY-MM-DD.html` so you have a historical archive.
- **Built-in Scheduler:** Uses the Python `schedule` library to run automatically every Monday at 7:00 AM.
- **Logging:** Tracks every execution in `report.log` so you have a record of successes and failures.

## How to Run Locally
1. Install requirements: 
    ```bash
    python -m pip install pandas matplotlib seaborn jinja2 schedule
    ```
2. Start the scheduler: 
    ```bash
    python generate_report.py
    ```
3. The script will run indefinitely in the terminal, waiting for Monday 7:00 AM.

## How to Test the Scheduler (Without Waiting a Week)
1. Open `generate_report.py`.
2. Change `schedule.every().monday.at("07:00").do(scheduled_job)` to `schedule.every(10).seconds.do(scheduled_job)`.
3. Run the script and wait 10 seconds. A new report should appear.
4. Change it back to Monday 7:00 AM when you're done testing.

## What the Output Looks Like
![Screenshot of HTML report.](sample_report.png)
*A screenshot of sample HTML report.*

## 💰 Pricing Note: Automated Report Retainer

**What is the monthly retainer for this?**
- **Monthly Retainer:** KES 7,000 / month

**Why this price?**
1. **Zero manual effort:** The Director wakes up Monday morning and the report is already in her folder. She doesn't have to ask anyone for it. 
2. **Data connection:** The script reads directly from the program's CSV. As the data updates, the report updates.
3. **Ongoing value:** This covers hosting the script (or ensuring the local task scheduler is running), monthly tweaks to the charts if the donor asks for new metrics, and technical support if the CSV format changes.

*It replaces 3 hours of manual data formatting every month and ensures the donor always receives a timely, polished update.*