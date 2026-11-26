#include <Wire.h>
#include <Adafruit_INA219.h>

Adafruit_INA219 ina219;

#define SDA_PIN 6
#define SCL_PIN 7

const uint32_t SAMPLE_INTERVAL_US = 5000; // 5 ms = 200 SPS
uint32_t lastSample = 0;

void setup() {
  Serial.begin(115200);
  delay(1000);

  Wire.begin(SDA_PIN, SCL_PIN);
  Wire.setClock(100000);

  if (!ina219.begin()) {
    Serial.println("ERROR,INA219_NOT_FOUND");
    while (true) {
      delay(1000);
    }
  }

  ina219.setCalibration_32V_1A();

  Serial.println("timestamp_us,current_mA,busVoltage_V,shuntVoltage_mV,loadVoltage_V,power_mW");
}

void loop() {
  uint32_t now = micros();

  if ((uint32_t)(now - lastSample) >= SAMPLE_INTERVAL_US) {
    lastSample = now;

    float shuntVoltage_mV = ina219.getShuntVoltage_mV();
    float busVoltage_V = ina219.getBusVoltage_V();

    float current_mA = shuntVoltage_mV / 0.1; // R100 = 0.1 ohm
    float loadVoltage_V = busVoltage_V + (shuntVoltage_mV / 1000.0);
    float power_mW = loadVoltage_V * current_mA;

    Serial.print(now);
    Serial.print(",");
    Serial.print(current_mA, 3);
    Serial.print(",");
    Serial.print(busVoltage_V, 4);
    Serial.print(",");
    Serial.print(shuntVoltage_mV, 4);
    Serial.print(",");
    Serial.print(loadVoltage_V, 4);
    Serial.print(",");
    Serial.println(power_mW, 3);
  }
}