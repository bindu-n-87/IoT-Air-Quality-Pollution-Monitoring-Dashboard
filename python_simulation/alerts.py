def get_alert_action(aqi_info):

    status = aqi_info["status"]

    if status == "Good":
        return {
            "led": "GREEN",
            "buzzer": "OFF",
            "notification": "Air quality is normal."
        }

    elif status == "Moderate":
        return {
            "led": "YELLOW",
            "buzzer": "OFF",
            "notification": "Monitor air quality."
        }

    elif status == "Poor":
        return {
            "led": "ORANGE",
            "buzzer": "SHORT BEEP",
            "notification": "Pollution warning detected."
        }

    else:
        return {
            "led": "RED",
            "buzzer": "CONTINUOUS",
            "notification": "EMERGENCY: Hazardous air quality detected!"
        }