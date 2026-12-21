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

    latest_before = None
    latest_after = None

    if latest.get("phase") == "after" and len(records) >= 2:
        previous = records[-2]

        if previous.get("phase") == "before":
            latest_before = previous
            latest_after = latest

    elif latest.get("phase") == "before":
        latest_before = latest

    else:
        # Compatibilidade com registros antigos
        latest_before = latest

    # Compatibilidade com registros antigos sem a coluna phase
    if latest_before is None and latest_after is None:
        latest_before = latest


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
        before_value = (
            latest_before.get(key) if latest_before else None
        )
        after_value = (
            latest_after.get(key) if latest_after else None
        )

        before_value = (
            escape(str(before_value))
            if before_value not in (None, "")
            else "N/A"
        )

        after_value = (
            escape(str(after_value))
            if after_value not in (None, "")
            else "N/A"
        )

        rows += f"""
        <tr>
            <th>{label}</th>
            <td>{before_value}</td>
            <td>{after_value}</td>
        </tr>
        """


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

<h2>Comparação: antes e depois do teste</h2>
<table>
    <tr>
        <th>Métrica</th>
        <th>Antes</th>
        <th>Depois</th>
    </tr>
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
