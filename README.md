# CSV Dashboard

A web-based data dashboard built with Python and Streamlit.
Upload any CSV file and instantly get an interactive table, statistics, and charts.

## Features
- Upload any CSV file
- View data in an interactive table
- See automatic statistics (mean, min, max, count)
- Visualize data with 4 chart types: bar, line, scatter, pie
- Choose X and Y axis for custom charts
- Dockerized for easy deployment

## Tech Stack
- Python
- Streamlit
- Pandas
- Matplotlib
- Docker

## Run Locally
git clone git@github.com:ashkanakbari-code/CSV-Dashboard.git
cd CSV-Dashboard
pip install -r requirements.txt
streamlit run app.py


## Run with Docker
docker build -t csv-dashboard .
docker run -p 8501:8501 csv-dashboard
