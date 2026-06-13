# IoT-Based Air Quality & Pollution Monitoring Dashboard

## Overview

This project is an IoT-based environmental monitoring system that measures air quality, temperature, and humidity, classifies pollution levels, generates alerts, stores historical data, and visualizes trends using dashboards and reports.

It includes both:

- Python-based simulation system (no hardware required)
- ESP32-based embedded system (Wokwi hardware simulation)

The system demonstrates real-world IoT workflows used in smart cities, industrial monitoring, and environmental analytics.

---

## Problem Statement

Air pollution is a major environmental and public health issue. Most people do not have access to real-time air quality information in their surroundings.

This project solves that by:

- Monitoring air quality in real time
- Detecting pollution levels
- Providing alerts for hazardous conditions
- Logging environmental data for analysis
- Visualizing trends for decision-making

---

## Objectives

- Simulate and measure air quality data
- Classify pollution levels using AQI logic
- Generate real-time alerts using LED and buzzer
- Store historical data in CSV format
- Generate charts and reports
- Integrate cloud dashboard using ThingSpeak (ESP32 version)

---

## System Architecture

Sensors (MQ135, DHT22)
        ↓
ESP32 / Python Simulation
        ↓
AQI Processing Engine
        ↓
Alert System (LED, Buzzer, Notifications)
        ↓
Data Logging (CSV)
        ↓
Visualization (Matplotlib Charts)
        ↓
Reports (TXT, CSV, PDF)
        ↓
Cloud Dashboard (ThingSpeak - ESP32 Version)

---

## Features

- Real-time air quality simulation and monitoring
- AQI classification (Good, Moderate, Poor, Hazardous)
- Risk assessment engine with recommendations
- LED and buzzer-based alert system
- Continuous sensor data stream
- CSV-based data logging
- Automated chart generation
- PDF and text report generation
- ESP32 Wokwi hardware simulation
- ThingSpeak cloud integration (hardware version)

---

## Tech Stack

### Software
- Python
- Pandas
- Matplotlib
- ReportLab

### Embedded / IoT
- ESP32
- Arduino IDE / Wokwi Simulator
- DHT22 Sensor (temperature & humidity)
- MQ135 Sensor (air quality simulation via potentiometer)

### Cloud (Optional)
- ThingSpeak IoT Platform

---

## Project Structure
IoT-Air-Quality-Pollution-Monitoring-Dashboard/
│
├── arduino_code/ # ESP32 embedded code
├── python_simulation/ # Simulation engine
├── dashboard/ # Chart generation + cloud integration
├── data/ # Sensor logs (CSV)
├── outputs/ # Generated charts
├── reports/ # TXT, CSV, PDF reports
├── docs/ # Project documentation
├── images/ # Screenshots for GitHub
│
├── main.py # Live monitoring system
├── requirements.txt # Python dependencies
└── README.md # Project documentation


---

## How It Works

### 1. Data Collection
- MQ135 sensor (simulated or potentiometer in Wokwi)
- DHT22 sensor for temperature and humidity

### 2. Processing
- AQI calculation based on sensor values
- Pollution classification engine

### 3. Alert System
- LED indicator for pollution level
- Buzzer activation for critical conditions

### 4. Data Logging
- All readings stored in CSV files for analysis

### 5. Visualization
- AQI trend graphs
- Temperature and humidity trends
- Pollution category distribution

### 6. Reporting
- Automated TXT, CSV, and PDF report generation

### 7. Cloud Dashboard (ESP32 Version)
- Data uploaded to ThingSpeak
- Real-time visualization using graphs

---

## AQI Classification

| AQI Range | Status     | Risk Level | Action |
|----------|-----------|-----------|--------|
| 0–100    | Good      | Low       | Safe environment |
| 101–200  | Moderate  | Medium    | Monitor conditions |
| 201–350  | Poor      | High      | Reduce exposure |
| 351+     | Hazardous | Critical  | Emergency alert |

---

## Hardware Setup (ESP32 - Wokwi)

### Components
- ESP32 DevKit V1
- DHT22 Sensor
- Potentiometer (MQ135 simulation)
- LED
- Buzzer

### Connections
- DHT22 → GPIO 4
- MQ135 (Potentiometer) → GPIO 34
- LED → GPIO 19
- Buzzer → GPIO 18

---

## Software Setup

### 1. Install Dependencies
pip install -r requirements.txt

### 2. Run Simulation
python main.py

### 3. Generate Charts
python dashboard/chart_generator.py

### 4. Generate Reports
python reports/report_generator.py

---

## ESP32 Wokwi Setup

1. Open Wokwi
2. Create ESP32 project
3. Add DHT22, potentiometer, LED, buzzer
4. Upload code from `arduino_code/`
5. Run simulation
6. Monitor Serial Output

---

## ThingSpeak Integration (Optional)

- Create ThingSpeak channel
- Add fields for AQI, temperature, humidity, status, alert
- Configure ESP32 to upload data using API key

---

## Outputs Generated

- Real-time sensor logs (CSV)
- AQI trend charts
- Temperature and humidity graphs
- Pollution distribution chart
- TXT report
- CSV summary report
- PDF report

---

## Future Improvements

- Machine learning-based AQI prediction
- Mobile app integration
- GPS-based pollution mapping
- MQTT-based real-time communication
- Physical deployment using real sensors
- Smart city integration

---

## Learning Outcomes

- IoT system design
- Embedded systems programming
- Sensor data processing
- AQI classification logic
- Data visualization techniques
- Cloud IoT integration
- Real-time monitoring systems

---

## Author

Student IoT Engineering Project  
Domain: Embedded Systems & Environmental Monitoring

---

## License

This project is for educational purposes only.