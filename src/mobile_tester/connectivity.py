import re

from .adb import ADBClient


def check_internet(host="8.8.8.8"):
    """Verifica a conectividade com a internet pelo Android."""

    adb = ADBClient()

    try:
        adb.execute([
            "shell", "ping", "-c", "1", "-W", "3", host
        ])
        return True

    except RuntimeError:
        return False


def measure_latency(host="8.8.8.8"):
    """Mede a latência da conexão em milissegundos."""

    adb = ADBClient()

    try:
        output = adb.execute([
            "shell", "ping", "-c", "1", "-W", "3", host
        ])

        match = re.search(r"time[=<]([\d.]+)\s*ms", output)

        if match:
            return float(match.group(1))

        return None

    except RuntimeError:
        return None
