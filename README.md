# Order-to-Delight Command Center

Interactive e-commerce analytics dashboard built on the Olist Brazilian
E-Commerce dataset (~100k orders).

**Live demo:** https://YOUR-APP-LINK.streamlit.app](https://olist-dashboard-4vlrhw2hqianh9rjysvfsw.streamlit.app/

## Features
- KPI cards: delivery time, approval time, revenue and orders with MoM change
- Orders created vs delivered trend
- Actual vs promised delivery time
- Payment type mix and on-time vs late deliveries
- Filters by period, customer state and product category

## Tech stack
Python, Pandas, Plotly, Streamlit

## Run locally
pip install -r requirements.txt
python prep.py
streamlit run app.py
