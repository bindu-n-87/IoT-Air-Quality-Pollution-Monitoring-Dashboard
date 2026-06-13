#include <DHTesp.h>

#define DHT_PIN 4
#define MQ135_PIN 34
#define LED_PIN 19
#define BUZZER_PIN 18

DHTesp dht;

void setup() {

  Serial.begin(115200);

  dht.setup(DHT_PIN, DHTesp::DHT22);

  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);

  Serial.println("Air Quality Monitoring Started");
}

void loop() {

  TempAndHumidity data = dht.getTempAndHumidity();

  int airQuality = analogRead(MQ135_PIN);

  String status;
  String alert;

  digitalWrite(LED_PIN, LOW);
  digitalWrite(BUZZER_PIN, LOW);

  if (airQuality <= 1000) {

    status = "GOOD";
    alert = "SAFE";
  }

  else if (airQuality <= 2000) {

    status = "MODERATE";
    alert = "MONITOR";

    digitalWrite(LED_PIN, HIGH);
  }

  else if (airQuality <= 3000) {

    status = "POOR";
    alert = "WARNING";

    digitalWrite(LED_PIN, HIGH);

    tone(BUZZER_PIN, 1000, 200);
  }

  else {

    status = "HAZARDOUS";
    alert = "EMERGENCY";

    digitalWrite(LED_PIN, HIGH);

    tone(BUZZER_PIN, 2000);
  }

  Serial.println("--------------------------------");

  Serial.print("Temperature : ");
  Serial.print(data.temperature);
  Serial.println(" C");

  Serial.print("Humidity    : ");
  Serial.print(data.humidity);
  Serial.println(" %");

  Serial.print("AQI Value   : ");
  Serial.println(airQuality);

  Serial.print("Status      : ");
  Serial.println(status);

  Serial.print("Alert       : ");
  Serial.println(alert);

  delay(3000);
}