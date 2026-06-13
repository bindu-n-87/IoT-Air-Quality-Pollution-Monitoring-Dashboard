import random


def generate_air_quality():
    """
    Simulate MQ135 sensor value
    """
    return random.randint(50, 500)


def generate_temperature():
    """
    Simulate DHT22 temperature
    """
    return round(random.uniform(20, 40), 1)


def generate_humidity():
    """
    Simulate DHT22 humidity
    """
    return round(random.uniform(30, 90), 1)


def classify_air_quality(aqi):

    if aqi <= 100:
        return "Good", "Safe"

    elif aqi <= 200:
        return "Moderate", "Monitor"

    elif aqi <= 350:
        return "Poor", "Warning"

    else:
        return "Hazardous", "Emergency"


if __name__ == "__main__":

    aqi = generate_air_quality()
    temp = generate_temperature()
    humidity = generate_humidity()

    status, alert = classify_air_quality(aqi)

    print("\n=== Air Quality Reading ===")
    print(f"AQI         : {aqi}")
    print(f"Temperature : {temp} °C")
    print(f"Humidity    : {humidity} %")
    print(f"Status      : {status}")
    print(f"Alert       : {alert}")