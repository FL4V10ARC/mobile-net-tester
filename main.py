

from mobile_tester.adb import ADBClient
from mobile_tester.network import get_network_info
from mobile_tester.logger import save_network_data


def main():
    print("\n===== MOBILE NET TESTER =====")

    # Identifica o dispositivo
    adb = ADBClient()
    device = adb.get_device_info()

    print("\n--- DISPOSITIVO ---")
    for key, value in device.items():
        print(f"{key}: {value}")

    # Coleta informações da rede
    info = get_network_info()

    print("\n--- REDE MÓVEL ---")
    for key, value in info.items():
        print(f"{key}: {value}")

    # Salva os dados no CSV
    save_network_data(info)

    print("\nRegistro salvo em reports/network_log.csv")
    print("==============================\n")


if __name__ == "__main__":
    main()
