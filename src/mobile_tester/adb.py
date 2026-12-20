
import subprocess


class ADBClient:

    def __init__(self):
        self.adb_path = "adb"

    def execute(self, command):
        try:
            result = subprocess.run(
                [self.adb_path, *command],
                capture_output=True,
                text=True,
                timeout=15
            )

            if result.returncode != 0:
                raise RuntimeError(result.stderr.strip())

            return result.stdout.strip()

        except subprocess.TimeoutExpired:
            raise RuntimeError("ADB command timed out")

        except FileNotFoundError:
            raise RuntimeError(
                "ADB não encontrado. Verifique se o Android Platform Tools está instalado."
            )

    def devices(self):
       return self.execute(["devices"])

    def get_model(self):
        return self.execute([
            "shell", "getprop", "ro.product.model"
        ])

    def get_android_version(self):
        return self.execute([
            "shell", "getprop", "ro.build.version.release"
        ])

    def get_operator(self):
        return self.execute([
            "shell", "getprop", "gsm.operator.alpha"
        ])

    def get_device_info(self):
        return {
            "model": self.get_model(),
            "android_version": self.get_android_version(),
            "operator": self.get_operator()
        }








