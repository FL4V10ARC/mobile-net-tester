import subprocess
import pytest


def adb_device_connected():
    try:
        result = subprocess.run(
            ["adb", "devices"],
            capture_output=True,
            text=True,
            timeout=10
        )

        return any(
            line.strip().endswith("\tdevice")
            for line in result.stdout.splitlines()[1:]
        )

    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False


requires_device = pytest.mark.skipif(
    not adb_device_connected(),
    reason="Dispositivo Android não conectado via ADB"
)
