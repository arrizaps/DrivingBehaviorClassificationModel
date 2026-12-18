import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

# Connect to database
conn = sqlite3.connect("driving_behavior.db")

# Retrieve telemetry data
driving_data = pd.read_sql_query(
    'SELECT * FROM telemetry ORDER BY "Time (s)"',
    conn
)

conn.close()

# Sidebar filters
st.sidebar.header("Filters")

# Time range filter
min_time = float(driving_data["Time (s)"].min())
max_time = float(driving_data["Time (s)"].max())

time_range = st.sidebar.slider(
    "Select Time Range (seconds)",
    min_value=min_time,
    max_value=max_time,
    value=(min_time, max_time)
)

# Brake status filter
brake_filter = st.sidebar.selectbox(
    "Brake Status",
    ["All", "Braking", "Not Braking"]
)

# Filter by time range
driving_data = driving_data[
    (driving_data["Time (s)"] >= time_range[0]) &
    (driving_data["Time (s)"] <= time_range[1])
]

# Filter by brake status
if brake_filter == "Braking":
    driving_data = driving_data[
        driving_data["Brake Status"] == 1
    ]

elif brake_filter == "Not Braking":
    driving_data = driving_data[
        driving_data["Brake Status"] == 0
    ]

# Handle empty results
if driving_data.empty:
    st.warning("No observations match the selected filters.")
    st.stop()


# Dashboard title
st.title("Driving Behavior Analytics Dashboard")

st.write("Analysis of simulated vehicle speed, acceleration, and braking behavior.")

# Calculate driving metrics
average_speed = driving_data["Speed (m/s)"].mean()

maximum_speed = driving_data["Speed (m/s)"].max()

average_acceleration = driving_data["Acceleration (m/s^2)"].mean()

braking_percentage = driving_data["Brake Status"].mean() * 100

# Display metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Average Speed", f"{average_speed:.2f} m/s")

col2.metric("Maximum Speed", f"{maximum_speed:.2f} m/s")

col3.metric("Avg. Acceleration", f"{average_acceleration:.2f} m/s²")

col4.metric("Braking Percentage", f"{braking_percentage:.1f}%")

# Speed visualization
st.subheader("Vehicle Speed Analysis")

speed_chart = px.line(
    driving_data,
    x="Time (s)",
    y="Speed (m/s)",
    title="Vehicle Speed Over Time"
)

st.plotly_chart(speed_chart)

# Acceleration visualization
st.subheader("Vehicle Acceleration Analysis")

acceleration_chart = px.line(
    driving_data,
    x="Time (s)",
    y="Acceleration (m/s^2)",
    title="Vehicle Acceleration Over Time"
)

st.plotly_chart(acceleration_chart)


# Braking behavior analysis
st.subheader("Braking Behavior Analysis")

braking_summary = driving_data.groupby("Brake Status")[
    ["Speed (m/s)", "Acceleration (m/s^2)"]
].mean()

st.dataframe(braking_summary)


# Display telemetry data
st.subheader("Vehicle Telemetry Data")

st.dataframe(driving_data)

