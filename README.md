# Basic Project: E-Commerce Sales Analysis

A beginner-friendly Data Analyst project using Python, Pandas, SQL concepts and Streamlit.

## Features
- Revenue, profit, order count and average order value KPIs
- Monthly sales trend
- Product, category and region analysis
- Interactive filters and CSV download
- SQL business questions in `schema.sql`

## Setup (Windows PowerShell)
1. Install Python 3.10 or newer.
2. Open this project folder in Terminal.
3. Create a virtual environment:
   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.
4. Install packages:
   ```powershell
   py -m pip install -r requirements.txt
   ```
5. Run analysis and generate charts:
   ```powershell
   py analyze.py
   ```
6. Start interactive dashboard:
   ```powershell
   streamlit run app.py
   ```
   Open the local URL shown in the terminal (usually http://localhost:8501).

## Dataset
`data/sales_data.csv` is synthetic sample data created for learning and demonstration. Replace it with a real dataset only after keeping the same column names.

## Portfolio note
Explain the business questions, data cleaning, KPIs, findings and recommendations in your project presentation. Do not describe synthetic sample results as real company results.
