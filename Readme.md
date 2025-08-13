# 📊 Automated CSV Data Aggregation and Visualization

## 📌 Project Brief
The **Automated CSV Data Aggregation and Visualization** project is a **Streamlit-based interactive dashboard** designed for analyzing sales data from a service company.  
It automatically **aggregates multiple CSV files** (one per month), cleans and processes the data, and generates **real-time visual insights** such as revenue trends, top-selling products, and sales KPIs.  
The tool is ideal for businesses and analysts who want to quickly consolidate monthly data without manual effort.

---

## ✨ Key Features
- **Automated CSV Aggregation** → Reads all `.csv` files from the `Data` folder and combines them.
- **Data Cleaning & Processing** → Handles missing values and ensures proper date/revenue formats.
- **Interactive Filters** → Filter sales by region, product, and date range.
- **KPI Dashboard** → Shows total revenue and total number of sales records.
- **Revenue Trends** → Line chart of revenue over time.
- **Top Products Chart** → Bar chart of highest revenue-generating products.
- **Download Options** → Export charts and filtered datasets.

---

## 📂 Project Structure

```
Automated-CSV-Data-Aggregation-and-Visualization/
│
├── Dashboard.py          # Main Streamlit app
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
└── Data/
    ├── January.csv
    ├── February.csv
    ├── March.csv
    ├── April.csv
    ├── May.csv
    └── June.csv
```

---

## 📄 Sample Dataset

The `Data` folder contains **6 months** of synthetic sales data for 2025:

| date       | product      | region | revenue |
|------------|-------------|--------|---------|
| 2025-01-01 | Consulting  | North  | 18750   |
| 2025-01-02 | Support     | South  | 29800   |
| ...        | ...         | ...    | ...     |

Each CSV file includes:
- `date` — Sale date
- `product` — Product/Service sold
- `region` — Sales region (North, South, East, West)
- `revenue` — Revenue generated in INR

---

## 🚀 How to Run Locally

1. **Clone this repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/automated-csv-data-aggregation-and-visualization.git
   cd automated-csv-data-aggregation-and-visualization
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**
   ```bash
   streamlit run Dashboard.py
   ```

4. **Open in browser**
   Streamlit will give you a local URL (usually `http://localhost:8501`) to view the dashboard.

---

## 🌐 Deployment

You can deploy this app on **[Streamlit Cloud](https://streamlit.io/cloud)** for free:

1. Push this project to GitHub
2. Go to Streamlit Cloud → Create New App
3. Link your repo, select `Dashboard.py` as the main file
4. Deploy 🚀

---

## 🛠 Tech Stack

- **Python** → Data handling & visualization
- **Streamlit** → Interactive dashboard UI
- **Pandas** → Data cleaning & aggregation
- **NumPy** → Numerical operations
- **Matplotlib & Seaborn** → Charts & plots

---
t.
