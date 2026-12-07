# 📊 Order-to-Delight Command Center

An interactive e-commerce analytics dashboard built using **Python, Pandas, Plotly and Streamlit**, powered by the Olist Brazilian E-Commerce dataset.

This project provides insights into e-commerce operations through interactive visualizations of order trends, delivery performance, revenue, payment methods and customer behaviour.

---

## 🚀 Dashboard Preview

### 1. Main Dashboard

The main dashboard provides an overview of important business metrics, including average delivery time, approval time, revenue, total orders and delivery performance.

![Dashboard Overview](screenshots/dashboard-overview.webp)

### 2. Interactive Filtering – Air Conditioning

Explore dashboard metrics by selecting a customer state and product category.

![Air Conditioning Filter](screenshots/filter-air-conditioning.webp)

### 3. Interactive Filtering – Audio

The dashboard dynamically updates the charts and KPIs based on the selected filters.

![Audio Category Filter](screenshots/filter-audio.webp)

---

## ✨ Features

- **KPI Cards:** Average delivery time, average approval time, revenue and total orders.
- **Order Trends:** Comparison of orders created versus orders delivered.
- **Delivery Performance:** Actual versus promised delivery time analysis.
- **Payment Analysis:** Distribution of orders across different payment methods.
- **Delivery Status:** Comparison of on-time and late deliveries.
- **Weekday Analysis:** Number of orders received on each weekday.
- **Interactive Filters:** Filter data by date period, customer state and product category.
- **Data Export:** Download filtered order data for further analysis.

---

## 📈 Key Metrics

The default dashboard view displays:

| Metric | Value |
|---|---:|
| Average Delivery Time | 12 days 13 hours |
| Average Approval Time | 10 hours 19 minutes |
| Revenue | R$ 13.54M |
| Total Orders | 99,092 |
| On-time Deliveries | 91.9% |
| Late Deliveries | 8.1% |

*Note: These values represent the dashboard overview screenshot. Metrics change dynamically when filters are applied.*

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming and application logic |
| Pandas | Data cleaning and manipulation |
| Plotly | Interactive data visualizations |
| Streamlit | Dashboard development |
| Olist Dataset | E-commerce data source |

---

## 📂 Project Structure

```text
olist-dashboard/
│
├── app.py
├── prep.py
├── requirements.txt
├── README.md
│
├── screenshots/
│   ├── dashboard-overview.webp
│   ├── filter-air-conditioning.webp
│   └── filter-audio.webp
│
└── data/
    └── Dataset files
```

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Abhi-25-MA/olist-dashboard.git
```

### 2. Navigate to the project directory

```bash
cd olist-dashboard
```

### 3. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Prepare the dataset

```bash
python prep.py
```

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

The dashboard will open in your browser at the local Streamlit address displayed in the terminal.

---

## 🌐 Live Demo

[View Live Dashboard](https://YOUR-APP-LINK.streamlit.app)

*Replace this placeholder with the actual deployed Streamlit URL.*

---

## 🎯 Project Objective

The objective of this project is to transform raw e-commerce data into meaningful business insights through interactive dashboards.

It helps explore order patterns, monitor delivery performance, understand payment preferences and evaluate operational metrics through data visualization.

---

## 👩‍💻 Author

**Abhinaya M A**

GitHub: [Abhi-25-MA](https://github.com/Abhi-25-MA)

---

⭐ If you find this project useful, feel free to explore the repository and share your feedback!