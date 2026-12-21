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

def set_airplane_mode(enabled):
    """Ativa ou desativa o modo avião pelo ADB."""
    state = "enable" if enabled else "disable"
    ADBClient().execute([
        "shell", "cmd", "connectivity",
        "airplane-mode", state
    ])


def set_mobile_data(enabled):
    """Ativa ou desativa os dados móveis pelo ADB."""
    state = "enable" if enabled else "disable"
    ADBClient().execute([
        "shell", "svc", "data", state
    ])


def run_airplane_mode_cycle(off_seconds=5, timeout=60):
    """Mede a reconexão preservando as configurações originais."""

    initial_airplane_state = get_airplane_mode_state()
    initial_mobile_data_state = get_mobile_data_state()

    if initial_airplane_state:
        raise RuntimeError(
            "O teste não pode começar com o modo avião ativado."
        )

    if not initial_mobile_data_state:
        raise RuntimeError(
            "O teste exige que os dados móveis estejam ativados."
        )

    try:
        set_airplane_mode(True)
        time.sleep(off_seconds)

    finally:
        try:
            set_airplane_mode(initial_airplane_state)
        finally:
            set_mobile_data(initial_mobile_data_state)

    return wait_for_reconnection(timeout=timeout)


def get_airplane_mode_state():
    """Retorna True se o modo avião estiver ativado."""
    output = ADBClient().execute([
        "shell", "settings", "get", "global", "airplane_mode_on"
    ])
    return output.strip() == "1"


def get_mobile_data_state():
    """Retorna True se os dados móveis estiverem ativados."""
    output = ADBClient().execute([
        "shell", "settings", "get", "global", "mobile_data"
    ])
    return output.strip() == "1"


def run_mobile_data_cycle(off_seconds=5, timeout=60):
    """Mede a reconexão após interromper os dados móveis."""

    initial_airplane_state = get_airplane_mode_state()
    initial_mobile_data_state = get_mobile_data_state()

    if initial_airplane_state:
        raise RuntimeError(
            "O teste não pode começar com o modo avião ativado."
        )

    if not initial_mobile_data_state:
        raise RuntimeError(
            "O teste exige que os dados móveis estejam ativados."
        )

    try:
        set_mobile_data(False)
        time.sleep(off_seconds)

    finally:
        set_mobile_data(initial_mobile_data_state)

    return wait_for_reconnection(timeout=timeout)
