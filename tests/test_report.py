import csv
from mobile_tester.report import generate_html_report


def test_generate_html_report_with_reconnection(tmp_path):
    csv_file = tmp_path / "network_log.csv"
    html_file = tmp_path / "network_report.html"

    fields = [
        "timestamp",
        "operator",
        "technology",
        "data_state",
        "rsrp",
        "rsrp_quality",
        "rsrq",
        "rsrq_quality",
        "rssnr",
        "rssnr_quality",
        "latency_ms",
        "reconnection_time_s"
    ]

    record = {
        "timestamp": "2026-12-20",
        "operator": "VIVO",
        "technology": "LTE",
        "data_state": "IN_SERVICE",
        "rsrp": "-95",
        "rsrp_quality": "Boa",
        "rsrq": "-11",
        "rsrq_quality": "Boa",
        "rssnr": "10",
        "rssnr_quality": "Boa",
        "latency_ms": "50",
        "reconnection_time_s": "3.5"
    }

    with open(csv_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerow(record)

    generate_html_report(
        filename=str(csv_file),
        output=str(html_file)
    )

    assert html_file.exists()

    html = html_file.read_text(encoding="utf-8")

    assert "Tempo de reconexão (s)" in html
    assert "Reconexão (s)" in html
    assert "3.5" in html
