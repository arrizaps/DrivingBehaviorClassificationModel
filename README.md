# DrivingBehaviorClassificationModel-
Interactive automotive telemetry analytics dashboard using Python, SQL, Plotly, and Streamlit.
# Driving Behavior Analytics Dashboard

## Overview
An interactive automotive analytics dashboard
designed to analyze simulated vehicle telemetry
data, including speed, acceleration, and braking
behavior.

The project demonstrates how structured automotive
data can be processed, stored, analyzed, and
visualized through an interactive web application.

## Features
- Vehicle speed and acceleration analysis
- Braking and non-braking behavior comparison
- Average and maximum speed metrics
- Braking percentage calculation
- Interactive time range and brake status filters
- Interactive telemetry visualizations
- SQLite database integration and SQL queries

## Technologies Used
- Python
- Pandas
- SQLite
- SQL
- Plotly
- Streamlit

## Dataset
The project uses a synthetic dataset containing
120 vehicle telemetry observations with four
variables:

- Time (s)
- Acceleration (m/s^2)
- Speed (m/s)
- Brake Status

The dataset is simulated for educational and
analytical purposes.

## How to Run
Install the required dependencies:

    pip install -r requirements.txt

Launch the dashboard:

    python -m streamlit run app.py

## Future Improvements
- Incorporate real-world vehicle telemetry datasets
- Expand driving behavior analysis
- Explore machine learning-based driving behavior
  classification
