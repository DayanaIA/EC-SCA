# EC-SCA Dataset: Energy Consumption Side-Channel Analysis for IoT Intrusion Detection

## 📌 General Description
This repository contains the **EC-SCA dataset**, a set of energy consumption data from IoT devices under benign and attack scenarios. The objective is to provide an experimental basis for studying **intrusion detection using side-channel analysis** in low-cost embedded systems.

The dataset includes current, voltage, and power measurements obtained from an **ESP8266** device under controlled conditions, with labels that differentiate between legitimate traffic and simulated attacks.

---

## ⚙️ Experimental Environment
The acquisition system consists of:

- **Target device:** ESP8266 board
- **Measurement module:** INA219 sensor in high-side configuration with a 0.1Ω shunt resistor
- **Acquisition system:** ESP32 board + laptop for CSV recording (Python)
- **Attack station:** Kali Linux with RT5572 Wi-Fi adapter
- **Power supply:** 5V DC regulated power supply
- **Complementary instrumentation:** Fluke 87V multimeter

The INA219 sensor communicates with the ESP32 via I²C (GPIO4-SDA, GPIO5-SCL), and samples are transmitted via USB serial to the recording system.
---

## 📊 Data Collection Scenarios
Each experimental session includes both **benign** and **attack** scenarios, executed at controlled intervals:

| Benign Scenarios | Duration | Attack Scenarios | Duration |
----------------------|----------|----------------------|----------|
| Idle (minimal activity) | 3 min | Port scanning (reconnaissance phase) | 5 min |
| Light communication (ICMP/ping) | 3 min | TCP flood (network-level overload) | 5 min |
| Legitimate HTTP traffic | 3 min | HTTP flood (application-level overload) | 5 min |
| — | — | CPU stress (local computational load) | 5 min |

Each scenario is repeated **10 times** to ensure statistical robustness.
---

## 🗂️ Dataset Structure
The data is stored in CSV files with the following convention:

``deviceid_scenario_runid.csv``

Each file contains:

``timestamp_us, current_mA, voltage_V, power_mW, label, scenario, run_id, device_id``

### Attributes
| Attribute | Unit | Description |
|----------------|--------|-------------|
| timestamp_us | µs | High-resolution timestamp |
| current_mA | mA | Current consumed by the ESP8266 |
| voltage_V | V | Measured supply voltage |
| power_mW | mW | Instantaneous power |
| label | — | Class label (e.g., ``benign_idle``, ``attack_scan``) |
| scenario | — | Category (benign/attack) |
| run_id | — | Run ID |
| device_id | — | Device ID |

---

## ✅ Validation and Quality
The dataset was validated considering:
- **Sensor Accuracy:** Comparison with an external multimeter.
- **Temporal Consistency:** Evaluation of sampling intervals (200 SPS, 5 ms).
- **Data Integrity:** Verification of missing, duplicate, or malformed rows.
- **Label Correctness:** Validation against the execution log.
- **Statistical Characterization:** Analysis of consumption patterns in benign scenarios vs. attacks.

---

## 🔍 Potential Uses
The EC-SCA dataset allows you to explore:

- Anomaly detection in embedded IoT devices.
- Classification of attacks based on energy consumption.
- Machine learning models applied to time series.
- Side-channel analysis in low-cost devices.

---

## 📂 Repository Organization
- `/data/` → CSV files organized by scenario, execution, and device.
- `/scripts/` → Python code for registration and validation.

