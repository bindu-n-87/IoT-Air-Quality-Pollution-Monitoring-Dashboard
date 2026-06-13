import time
from datetime import datetime

from python_simulation.simulator import (
    generate_air_quality,
    generate_temperature,
    generate_humidity,
    classify_air_quality
)


def display_reading():

    aqi = generate_air_quality()
    temp = generate_temperature()
    humidity = generate_humidity()

    status, alert = classify_air_quality(aqi)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n" + "=" * 50)
    print(f"Timestamp   : {timestamp}")
    print(f"AQI         : {aqi}")
    print(f"Temperature : {temp} °C")
    print(f"Humidity    : {humidity} %")
    print(f"Status      : {status}")
    print(f"Alert       : {alert}")
    print("=" * 50)

    return {
        "timestamp": timestamp,
        "aqi": aqi,
        "temperature": temp,
        "humidity": humidity,
        "status": status,
        "alert": alert
    }


def main():

    print("\nStarting Air Quality Monitoring System...\n")

    while True:
        display_reading()
        time.sleep(3)


if __name__ == "__main__":
    main()