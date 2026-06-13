#include <WiFi.h>
#include <ThingSpeak.h>
#include <DHTesp.h>

const char* WIFI_NAME = "Wokwi-GUEST";
const char* WIFI_PASSWORD = "";
unsigned long CHANNEL_ID = 3*****9;
const char* WRITE_API_KEY = "W************6";

#define DHT_PIN 4
#define MQ135_PIN 34
#define LED_PIN 19
#define BUZZER_PIN 18

DHTesp dht;

WiFiClient client;

void setup() {

  Serial.begin(115200);

  dht.setup(DHT_PIN, DHTesp::DHT22);

  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);

  Serial.println("Air Quality Monitoring Started");

  WiFi.begin(WIFI_NAME, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println();
  Serial.println("WiFi Connected");
  ThingSpeak.begin(client);

}

void loop() {

  TempAndHumidity data = dht.getTempAndHumidity();

  int airQuality = analogRead(MQ135_PIN);

  int statusCode = 0;
  int alertCode = 0;
  
  String status;
  String alert;

  digitalWrite(LED_PIN, LOW);
  digitalWrite(BUZZER_PIN, LOW);

  if (airQuality <= 1000) {

    status = "GOOD";
    alert = "SAFE";
    statusCode = 1;
    alertCode = 1;
  }

  else if (airQuality <= 2000) {

    status = "MODERATE";
    alert = "MONITOR";
    statusCode = 2;
    alertCode = 2;

    digitalWrite(LED_PIN, HIGH);
  }

  else if (airQuality <= 3000) {

    status = "POOR";
    alert = "WARNING";
    statusCode = 3;
    alertCode = 3;

    digitalWrite(LED_PIN, HIGH);

    tone(BUZZER_PIN, 1000, 200);
  }

  else {

    status = "HAZARDOUS";
    alert = "EMERGENCY";
    statusCode = 4;
    alertCode = 4;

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

  ThingSpeak.setField(1, airQuality);
  ThingSpeak.setField(2, data.temperature);
  ThingSpeak.setField(3, data.humidity);
  ThingSpeak.setField(4, statusCode);
  ThingSpeak.setField(5, alertCode);
  int response = ThingSpeak.writeFields(
    CHANNEL_ID,
    WRITE_API_KEY
  );
  if(response == 200)
  {
    Serial.println("Data uploaded successfully");
  }
  else
  {
    Serial.print("Upload failed: ");
    Serial.println(response);
  }

  delay(3000);
}