# Vehicle Listings Dashboard

This project is a simple Streamlit application for exploring a dataset of used car listings in the US. The app reads `vehicles_us.csv` and provides two interactive Plotly visualizations:

- A histogram of vehicle odometer values
- A scatter plot comparing odometer and price

## Live App

The deployed application is available on Render:

https://tripleten-project7.onrender.com

## Requirements

- Python 3
- Packages listed in `requirements.txt`

## Installation

Create and activate a virtual environment, then install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the App Locally

Start the Streamlit server with:

```bash
streamlit run app.py
```

When the app opens in the browser, use the buttons to generate each chart.

## Project Files

- `app.py`: Streamlit application
- `vehicles_us.csv`: source dataset
- `notebooks/EDA.ipynb`: exploratory notebook
- `requirements.txt`: project dependencies

## Notes

- The scatter plot uses `odometer` on the x-axis and `price` on the y-axis.
- Rows with missing `odometer` or `price` values are excluded from the scatter plot.
