import subprocess


def check_internet(host="8.8.8.8"):
    """Verifica se existe conectividade com a internet."""

    try:
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "3", host],
            capture_output=True,
            text=True
        )

        return result.returncode == 0

    except FileNotFoundError:
        return False
