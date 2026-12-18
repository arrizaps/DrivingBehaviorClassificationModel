import pandas as pd
import plotly.express as px
import sqlite3

driving_data = pd.read_csv("driving_telemetry_sample.csv")

print(driving_data.head())
print(driving_data.info())
print(driving_data.describe())

# Analyze braking behavior

braking_data = driving_data[driving_data["Brake Status"] == 1]

print("Total braking observations:", len(braking_data))

print("\nAverage speed while braking:")
print(braking_data["Speed (m/s)"].mean())

print("\nAverage acceleration while braking:")
print(braking_data["Acceleration (m/s^2)"].mean())

print("\nBraking data:")
print(braking_data.head())

# Compare braking and non-braking behavior

print("Average speed by brake status:")
print(driving_data.groupby("Brake Status")["Speed (m/s)"].mean())

print("\nAverage acceleration by brake status:")
print(driving_data.groupby("Brake Status")["Acceleration (m/s^2)"].mean())


# Create speed over time chart

fig = px.line(
    driving_data,
    x="Time (s)",
    y="Speed (m/s)",
    title="Vehicle Speed Over Time"
)

fig.show()

fig = px.line(
    driving_data,
    x="Time (s)",
    y="Acceleration (m/s^2)",
    title="Vehicle Acceleration Over Time"
)

fig.show()

# Create SQLite database
conn = sqlite3.connect("driving_behavior.db")

# Store driving data in database
driving_data.to_sql(
    "telemetry",
    conn,
    if_exists="replace",
    index=False
)

print("\nDriving data successfully stored in database.")

# Retrieve data from database
query = """
SELECT *
FROM telemetry
LIMIT 5
"""

result = pd.read_sql_query(query, conn)

print("\nData retrieved from SQLite:")
print(result)

# Compare driving conditions using SQL
query = """
SELECT
    "Brake Status",
    COUNT(*) AS total_observations,
    AVG("Speed (m/s)") AS average_speed,
    AVG("Acceleration (m/s^2)") AS average_acceleration
FROM telemetry
GROUP BY "Brake Status"
"""

result = pd.read_sql_query(query, conn)

print("\nDriving behavior analysis using SQL:")
print(result)

# Close database connection
conn.close()




