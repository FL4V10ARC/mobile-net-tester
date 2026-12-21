import re
import subprocess


def adb_command(*args):
    """Executa comandos ADB."""
    result = subprocess.run(
        ["adb", *args],
        capture_output=True,
        text=True,
        timeout=15
    )

    if result.returncode != 0:
        raise RuntimeError(
            result.stderr.strip() or "Erro ao executar ADB"
        )

    return result.stdout.strip()


def get_property(name):
    """Obtém propriedades do Android."""
    value = adb_command("shell", "getprop", name)

    values = [
        item.strip()
        for item in value.split(",")
        if item.strip()
    ]

    return values[-1] if values else None


def valid_metric(value):
    """Identifica métricas indisponíveis."""
    number = int(value)

    if number == 2147483647:
        return None

    return number


def get_network_info():
    """Coleta informações da rede móvel."""

    registry = adb_command(
        "shell",
        "dumpsys",
        "telephony.registry"
    )

    # Procura todas as tecnologias disponíveis.
    technologies = re.findall(
        r"getRilDataRadioTechnology=\d+\(([^)]+)\)",
        registry
    )

    # Prioriza a última tecnologia reconhecida.
    technology = next(
        (
            item for item in reversed(technologies)
            if item != "Unknown"
        ),
        None
    )

    # Procura todos os estados de registro de dados.
    states = re.findall(
        r"mDataRegState=\d+\(([^)]+)\)",
        registry
    )

    # Prioriza IN_SERVICE quando encontrado.
    data_state = (
        "IN_SERVICE"
        if "IN_SERVICE" in states
        else states[-1] if states else None
    )


    # Primeiro tenta obter as métricas do sinal principal LTE.
    signal = re.search(
        r"mSignalStrength=SignalStrength:\{.*?"
        r"mLte=CellSignalStrengthLte:.*?"
        r"rsrp=(-?\d+).*?"
        r"rsrq=(-?\d+).*?"
        r"rssnr=(-?\d+)",
        registry,
        re.DOTALL
    )

    # Se o sinal principal estiver inválido, procura a célula LTE registrada.
    if not signal:
        signal = re.search(
            r"mRegistered=YES.*?"
            r"CellSignalStrengthLte:.*?"
            r"rsrp=(-?\d+).*?"
            r"rsrq=(-?\d+).*?"
            r"rssnr=(-?\d+)",
            registry,
            re.DOTALL
        )

    rsrp = None
    rsrq = None
    rssnr = None

    if signal:
        rsrp = valid_metric(signal.group(1))
        rsrq = valid_metric(signal.group(2))
        rssnr = valid_metric(signal.group(3))

    return {
        "operator": get_property("gsm.operator.alpha"),
        "operator_code": get_property("gsm.operator.numeric"),
        "technology": technology,
        "data_state": data_state,
        "rsrp": rsrp,
        "rsrq": rsrq,
        "rssnr": rssnr,
    }
