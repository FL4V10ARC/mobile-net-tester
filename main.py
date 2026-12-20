
from mobile_tester.adb import ADBClient
from mobile_tester.network import get_network_info
from mobile_tester.logger import save_network_data
from mobile_tester.report import generate_html_report
from mobile_tester.connectivity import (
    measure_latency,
    run_airplane_mode_cycle
)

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

    latency = measure_latency()
    info["latency_ms"] = latency

    info["reconnection_time_s"] = None

    answer = input(
           "\nDeseja testar a reconexão ativando o modo avião? (s/n): "
    ).strip().lower()

    if answer == "s":
        print("\nIniciando teste de reconexão...")
        info["reconnection_time_s"] = run_airplane_mode_cycle()

        if info["reconnection_time_s"] is not None:
           print(
               f"Reconexão concluída em "
               f"{info['reconnection_time_s']} segundos."
            )
        else:
           print("A rede não retornou dentro do tempo limite.")
    else:
        print("Teste de reconexão ignorado.")

    print("\n--- REDE MÓVEL ---")
    for key, value in info.items():
        print(f"{key}: {value}")

    # Salva os dados no CSV
    save_network_data(info)

    print("\nRegistro salvo em reports/network_log.csv")
    print("==============================\n")
    generate_html_report()
    print("Relatório HTML gerado em reports/network_report.html")

if __name__ == "__main__":
    main()
