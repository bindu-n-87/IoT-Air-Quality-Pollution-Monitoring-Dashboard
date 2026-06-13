import os
import pandas as pd
import matplotlib.pyplot as plt


CSV_FILE = "data/air_quality_logs.csv"
OUTPUT_DIR = "outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def generate_charts():

    if not os.path.exists(CSV_FILE):
        print("CSV file not found.")
        return

    df = pd.read_csv(CSV_FILE)

    if len(df) == 0:
        print("No data available.")
        return

    # ---------------------------
    # AQI Trend
    # ---------------------------

    plt.figure(figsize=(10, 5))
    plt.plot(df["AQI"])
    plt.title("Air Quality Index Trend")
    plt.xlabel("Reading Number")
    plt.ylabel("AQI")
    plt.grid(True)

    plt.savefig(
        os.path.join(
            OUTPUT_DIR,
            "aqi_trend.png"
        )
    )

    plt.close()

    # ---------------------------
    # Temperature Trend
    # ---------------------------

    plt.figure(figsize=(10, 5))
    plt.plot(df["Temperature"])

    plt.title("Temperature Trend")
    plt.xlabel("Reading Number")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)

    plt.savefig(
        os.path.join(
            OUTPUT_DIR,
            "temperature_trend.png"
        )
    )

    plt.close()

    # ---------------------------
    # Humidity Trend
    # ---------------------------

    plt.figure(figsize=(10, 5))
    plt.plot(df["Humidity"])

    plt.title("Humidity Trend")
    plt.xlabel("Reading Number")
    plt.ylabel("Humidity (%)")
    plt.grid(True)

    plt.savefig(
        os.path.join(
            OUTPUT_DIR,
            "humidity_trend.png"
        )
    )

    plt.close()

    # ---------------------------
    # Pollution Categories
    # ---------------------------

    category_counts = df["Status"].value_counts()

    plt.figure(figsize=(8, 6))
    category_counts.plot(kind="bar")

    plt.title("Pollution Category Distribution")
    plt.xlabel("Category")
    plt.ylabel("Count")

    plt.savefig(
        os.path.join(
            OUTPUT_DIR,
            "pollution_distribution.png"
        )
    )

    plt.close()

    print("\nCharts generated successfully.")

if __name__ == "__main__":
    generate_charts()