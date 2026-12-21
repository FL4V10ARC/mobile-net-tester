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


def test_generate_html_report_compares_before_and_after(tmp_path):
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
        "reconnection_time_s",
        "phase"
    ]

    before = {
        "timestamp": "2026-12-20 10:00",
        "operator": "VIVO",
        "technology": "LTE",
        "data_state": "IN_SERVICE",
        "rsrp": "-100",
        "rsrp_quality": "Regular",
        "rsrq": "-13",
        "rsrq_quality": "Regular",
        "rssnr": "8",
        "rssnr_quality": "Boa",
        "latency_ms": "50",
        "reconnection_time_s": "",
        "phase": "before"
    }

    after = {
        "timestamp": "2026-12-20 10:01",
        "operator": "VIVO",
        "technology": "LTE",
        "data_state": "IN_SERVICE",
        "rsrp": "-95",
        "rsrp_quality": "Boa",
        "rsrq": "-11",
        "rsrq_quality": "Boa",
        "rssnr": "10",
        "rssnr_quality": "Boa",
        "latency_ms": "35",
        "reconnection_time_s": "3.5",
        "phase": "after"
    }

    with open(csv_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerow(before)
        writer.writerow(after)

    generate_html_report(
        filename=str(csv_file),
        output=str(html_file)
    )

    html = html_file.read_text(encoding="utf-8")

    assert "Comparação: antes e depois do teste" in html
    assert "50" in html
    assert "35" in html
    assert "3.5" in html


def test_generate_html_report_without_after_phase(tmp_path):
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
        "reconnection_time_s",
        "phase"
    ]

    before = {
        "timestamp": "2026-12-20 10:00",
        "operator": "VIVO",
        "technology": "LTE",
        "data_state": "IN_SERVICE",
        "rsrp": "-100",
        "rsrp_quality": "Regular",
        "rsrq": "-13",
        "rsrq_quality": "Regular",
        "rssnr": "8",
        "rssnr_quality": "Boa",
        "latency_ms": "50",
        "reconnection_time_s": "",
        "phase": "before"
    }

    with open(csv_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerow(before)

    generate_html_report(
        filename=str(csv_file),
        output=str(html_file)
    )

    html = html_file.read_text(encoding="utf-8")

    assert "Comparação: antes e depois do teste" in html
    assert "<td>50</td>" in html
    assert "<td>N/A</td>" in html
