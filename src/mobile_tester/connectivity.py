import re
import time

from .adb import ADBClient
from .network import get_network_info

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

def wait_for_reconnection(timeout=60, interval=2):
    """Aguarda a rede móvel retornar ao estado IN_SERVICE."""

    start_time = time.monotonic()
    deadline = start_time + timeout

    while time.monotonic() < deadline:
        info = get_network_info()

        if info.get("data_state") == "IN_SERVICE":
            return round(time.monotonic() - start_time, 2)

        time.sleep(interval)

    return None
