# System Architecture

## Overview

The IoT Air Quality Monitoring Dashboard collects environmental data,
classifies pollution levels, generates alerts, stores logs,
and produces reports and visualizations.

## Components

### Input Layer

- MQ135 Air Quality Sensor (simulated)
- DHT22 Temperature Sensor (simulated)
- DHT22 Humidity Sensor (simulated)

### Processing Layer

- AQI Classification Engine
- Risk Assessment Engine
- Alert System

### Storage Layer

- CSV Logging
- TXT Reports
- PDF Reports

### Visualization Layer

- AQI Trend Charts
- Temperature Charts
- Humidity Charts
- Pollution Distribution Charts

### Dashboard Layer

- ThingSpeak Cloud Dashboard
- Real-Time Monitoring

## Workflow

Sensors
↓
Data Collection
↓
AQI Classification
↓
Alert Generation
↓
CSV Logging
↓
Charts & Reports
↓
Dashboard