import csv
import os
from html import escape


def generate_html_report(
    filename="reports/network_log.csv",
    output="reports/network_report.html"
):
    """Gera um relatório HTML com os dados coletados."""

    if not os.path.exists(filename):
        raise FileNotFoundError(
            f"Arquivo não encontrado: {filename}"
        )

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    if not records:
        raise ValueError("O arquivo CSV não possui registros.")

    latest = records[-1]

    history_rows = ""

    for record in records:
        history_rows += f"""
        <tr>
            <td>{escape(record.get('timestamp', 'N/A'))}</td>
            <td>{escape(record.get('technology', 'N/A'))}</td>
            <td>{escape(record.get('rsrp', 'N/A'))}</td>
            <td>{escape(record.get('rsrq', 'N/A'))}</td>
            <td>{escape(record.get('rssnr', 'N/A'))}</td>
            <td>{escape(record.get('latency_ms', 'N/A'))}</td>
	    <td>{escape(record.get('reconnection_time_s') or 'N/A')}</td>
        </tr>
        """

    fields = [
        ("Operadora", "operator"),
        ("Tecnologia", "technology"),
        ("Estado da rede", "data_state"),
        ("RSRP", "rsrp"),
        ("Qualidade RSRP", "rsrp_quality"),
        ("RSRQ", "rsrq"),
        ("Qualidade RSRQ", "rsrq_quality"),
        ("RSSNR", "rssnr"),
        ("Qualidade RSSNR", "rssnr_quality"),
        ("Latência (ms)", "latency_ms"),
	("Tempo de reconexão (s)", "reconnection_time_s"),
        ]

    rows = ""

    for label, key in fields:
        value = escape(str(latest.get(key, "N/A")))
        rows += f"<tr><th>{label}</th><td>{value}</td></tr>"

    html = f"""
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Mobile Net Tester</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f2f4f8;
                margin: 40px;
                color: #222;
            }}
            main {{
                max-width: 700px;
                margin: auto;
                background: white;
                padding: 30px;
                border-radius: 12px;
            }}
            h1 {{ color: #174ea6; }}
            table {{
                width: 100%;
                border-collapse: collapse;
            }}
            th, td {{
                padding: 12px;
                border-bottom: 1px solid #ddd;
                text-align: left;
            }}
            th {{ width: 55%; }}
        </style>
    </head>
    <body>
        <main>
            <h1>Mobile Net Tester</h1>
            <p>Relatório da última coleta de rede móvel</p>
            <p>Total de registros: {len(records)}</p>
            <h2>Última coleta</h2>
<table>
    {rows}
</table>

<h2>Histórico de coletas</h2>
<table>
    <tr>
        <th>Data e hora</th>
        <th>Tecnologia</th>
        <th>RSRP</th>
        <th>RSRQ</th>
        <th>RSSNR</th>
        <th>Latência (ms)</th>
	<th>Reconexão (s)</th>
    </tr>
    {history_rows}
</table>
        </main>
    </body>
    </html>
    """

    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)

    with open(output, "w", encoding="utf-8") as file:
        file.write(html)

    return output
