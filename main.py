import time
import os
import pandas as pd
from datetime import datetime

from python_simulation.alerts import get_alert_action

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

    aqi_info = classify_air_quality(aqi)

    alert_action = get_alert_action(aqi_info)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    record = {
        "Timestamp": timestamp,
        "AQI": aqi,
        "Temperature": temp,
        "Humidity": humidity,
        "Status": aqi_info["status"],
        "Alert": aqi_info["alert"],
        "Risk": aqi_info["risk"],
        "Color": aqi_info["color"],
        "Recommendation": aqi_info["recommendation"],
        "LED_Status": alert_action["led"],
        "Buzzer_Status": alert_action["buzzer"],
        "Notification": alert_action["notification"]
    }

    print("\n" + "=" * 60)
    
    print(f"Timestamp      : {timestamp}")
    print(f"AQI            : {aqi}")
    print(f"Temperature    : {temp} °C")
    print(f"Humidity       : {humidity} %")

    print(f"Status         : {aqi_info['status']}")
    print(f"Risk Level     : {aqi_info['risk']}")
    print(f"Alert          : {aqi_info['alert']}")
    print(f"Color Code     : {aqi_info['color']}")

    print(
        f"Recommendation : "
        f"{aqi_info['recommendation']}"
    )

    print(f"LED Status     : {alert_action['led']}")
    print(f"Buzzer Status  : {alert_action['buzzer']}")
    print(f"Notification   : {alert_action['notification']}")

    if aqi_info["status"] == "Hazardous":
        
        print("\n")
        print("!!! EMERGENCY AIR QUALITY ALERT !!!")
        print("Immediate action recommended.")

    print("=" * 60)

    save_to_csv(record)


def main():

    print("\nStarting Air Quality Monitoring System...\n")

    while True:
        display_reading()
        time.sleep(3)


if __name__ == "__main__":
    main()