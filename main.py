import time
import os
import pandas as pd
from datetime import datetime

from python_simulation.simulator import (
    generate_air_quality,
    generate_temperature,
    generate_humidity,
    classify_air_quality
)

CSV_FILE = "data/air_quality_logs.csv"


def save_to_csv(record):

    os.makedirs("data", exist_ok=True)

    df = pd.DataFrame([record])

    if not os.path.exists(CSV_FILE):
        df.to_csv(CSV_FILE, index=False)

    else:
        df.to_csv(
            CSV_FILE,
            mode="a",
            header=False,
            index=False
        )


def display_reading():

    aqi = generate_air_quality()
    temp = generate_temperature()
    humidity = generate_humidity()

    status, alert = classify_air_quality(aqi)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    record = {
        "Timestamp": timestamp,
        "AQI": aqi,
        "Temperature": temp,
        "Humidity": humidity,
        "Status": status,
        "Alert": alert
    }

    print("\n" + "=" * 50)
    print(f"Timestamp   : {timestamp}")
    print(f"AQI         : {aqi}")
    print(f"Temperature : {temp} °C")
    print(f"Humidity    : {humidity} %")
    print(f"Status      : {status}")
    print(f"Alert       : {alert}")
    print("=" * 50)

    save_to_csv(record)


def main():

    print("\nStarting Air Quality Monitoring System...\n")

    while True:
        display_reading()
        time.sleep(3)


if __name__ == "__main__":
    main()