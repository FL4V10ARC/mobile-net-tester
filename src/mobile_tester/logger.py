
import csv
import os
from datetime import datetime

from .signal import analyze_signal


def save_network_data(info, filename="reports/network_log.csv"):
    os.makedirs(os.path.dirname(filename) or ".", exist_ok=True)

    quality = analyze_signal(info)

    fieldnames = [
        "timestamp",
        "operator",
        "technology",
        "data_state",
        "rsrp",
        "rsrq",
        "rssnr",
        "latency_ms",
        "reconnection_time_s",
        "rsrp_quality",
        "rsrq_quality",
        "rssnr_quality",
        "phase"
    ]

    file_exists = os.path.isfile(filename)

    # Atualiza o cabeçalho preservando registros antigos.
    if file_exists and os.path.getsize(filename) > 0:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            old_records = list(reader)
            old_fields = reader.fieldnames or []

        if old_fields != fieldnames:
            with open(filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(old_records)

    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists or os.path.getsize(filename) == 0:
            writer.writeheader()

        row = {
            "timestamp": datetime.now().isoformat(),
            "operator": info.get("operator"),
            "technology": info.get("technology"),
            "data_state": info.get("data_state"),
            "rsrp": info.get("rsrp"),
            "rsrq": info.get("rsrq"),
            "rssnr": info.get("rssnr"),
            "latency_ms": info.get("latency_ms"),
            "reconnection_time_s": info.get("reconnection_time_s"),
            **quality,
            "phase": info.get("phase")
        }

        writer.writerow(row)
