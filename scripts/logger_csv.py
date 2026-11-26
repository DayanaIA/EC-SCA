"""
CSV logger for the EC-SCA experiment.

Purpose:
- Read data from the ESP32-C6 over the serial port
- Validate received lines
- Add scenario labels
- Save to CSV
- Record basic run metadata

Example usage:
python logger_csv.py --port COM3 --label benign --scenario benign_idle --run-id 1 --duration 180
"""

import argparse
import csv
import json
import serial
import time
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(description="EC-SCA Serial Logger")

    parser.add_argument("--port", required=True, help="COM3 no Windows ou /dev/ttyACM0 no Linux")
    parser.add_argument("--baud", type=int, default=115200)

    parser.add_argument("--label", required=True, choices=["benign", "attack"])
    parser.add_argument("--scenario", required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--device-id", default="esp8266mod_01")

    parser.add_argument("--duration", type=int, default=180, help="Duração da coleta em segundos")
    parser.add_argument("--out", default="dataset", help="Pasta de saída")

    parser.add_argument("--sampling-rate", default="200SPS")
    parser.add_argument("--sampling-interval-ms", default="5")
    parser.add_argument("--sensor", default="INA219_R100")
    parser.add_argument("--collector", default="ESP32-C6")
    parser.add_argument("--target", default="ESP8266MOD")

    return parser.parse_args()


def main():
    args = parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(exist_ok=True)

    timestamp_name = int(time.time())

    base_name = (
        f"{args.device_id}_{args.scenario}_run{args.run_id}_{timestamp_name}"
    )

    csv_path = out_dir / f"{base_name}.csv"
    meta_path = out_dir / f"{base_name}.json"

    metadata = {
        "device_id": args.device_id,
        "target": args.target,
        "collector": args.collector,
        "sensor": args.sensor,
        "label": args.label,
        "scenario": args.scenario,
        "run_id": args.run_id,
        "duration_s": args.duration,
        "sampling_rate": args.sampling_rate,
        "sampling_interval_ms": args.sampling_interval_ms,
        "created_at_unix": timestamp_name,
        "serial_port": args.port,
        "baud": args.baud,
    }

    with open(meta_path, "w", encoding="utf-8") as mf:
        json.dump(metadata, mf, indent=2)

    print(f"[INFO] Metadata salvo em: {meta_path}")
    print(f"[INFO] Abrindo serial {args.port} em {args.baud} baud...")

    ser = serial.Serial(args.port, args.baud, timeout=2)
    time.sleep(2)

    start = time.time()
    valid_rows = 0
    invalid_rows = 0

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow([
            "pc_time_s",
            "timestamp_us",
            "current_mA",
            "busVoltage_V",
            "shuntVoltage_mV",
            "loadVoltage_V",
            "power_mW",
            "sample_id",
            "missed_samples",
            "label",
            "scenario",
            "run_id",
            "device_id"
        ])

        print(f"[INFO] Coletando cenário: {args.scenario}")
        print(f"[INFO] Duração: {args.duration} s")

        while time.time() - start < args.duration:
            raw = ser.readline().decode(errors="ignore").strip()

            if not raw:
                continue

            if raw.startswith("timestamp") or raw.startswith("ESP32") or raw.startswith("INA219") or raw.startswith("Initializing"):
                continue

            if raw.startswith("ERROR"):
                print(f"[ERROR] {raw}")
                continue

            parts = raw.split(",")

            # Expected:
            # timestamp,current,bus,shunt,load,power,sample_id,missed
            if len(parts) != 8:
                invalid_rows += 1
                continue

            try:
                timestamp_us = int(parts[0])
                current_mA = float(parts[1])
                busVoltage_V = float(parts[2])
                shuntVoltage_mV = float(parts[3])
                loadVoltage_V = float(parts[4])
                power_mW = float(parts[5])
                sample_id = int(parts[6])
                missed_samples = int(parts[7])
            except ValueError:
                invalid_rows += 1
                continue

            writer.writerow([
                time.time(),
                timestamp_us,
                current_mA,
                busVoltage_V,
                shuntVoltage_mV,
                loadVoltage_V,
                power_mW,
                sample_id,
                missed_samples,
                args.label,
                args.scenario,
                args.run_id,
                args.device_id
            ])

            valid_rows += 1

    ser.close()

    print("[INFO] Coleta finalizada.")
    print(f"[INFO] CSV salvo em: {csv_path}")
    print(f"[INFO] Linhas válidas: {valid_rows}")
    print(f"[INFO] Linhas inválidas: {invalid_rows}")


if __name__ == "__main__":
    main()