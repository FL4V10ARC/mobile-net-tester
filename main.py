
import time

from mobile_tester.adb import ADBClient
from mobile_tester.network import get_network_info
from mobile_tester.logger import save_network_data
from mobile_tester.report import generate_html_report
from mobile_tester.connectivity import (
    measure_latency,
    run_airplane_mode_cycle,
    run_mobile_data_cycle
)

def main():
    print("\n===== MOBILE NET TESTER =====")

    # Identifica o dispositivo
    adb = ADBClient()
    device = adb.get_device_info()

    print("\n--- DISPOSITIVO ---")
    for key, value in device.items():
        print(f"{key}: {value}")


    # Coleta os dados da rede antes do teste
    info_before = get_network_info()
    info_before["latency_ms"] = measure_latency()
    info_before["reconnection_time_s"] = None
    info_before["phase"] = "before"

    # Salva a primeira coleta no CSV
    save_network_data(info_before)

    print("\n--- TESTE DE CONECTIVIDADE ---")
    answer = input(
        "\nEscolha o teste:\n"
        "[a] Modo avião\n"
        "[d] Dados móveis\n"
        "[n] Não executar teste\n"
        "Opção: "
    ).strip().lower()

    reconnection_time = None
    test_executed = False

    if answer == "a":
        print("\nIniciando teste com modo avião...")
        reconnection_time = run_airplane_mode_cycle()
        test_executed = True

    elif answer == "d":
        print("\nIniciando teste com dados móveis...")
        reconnection_time = run_mobile_data_cycle()
        test_executed = True

    elif answer == "n":
        print("\nTeste ignorado.")

    else:
        print("\nOpção inválida. Nenhum teste executado.")

    if test_executed:
        if reconnection_time is not None:
            print(
                f"Reconexão concluída em "
                f"{reconnection_time} segundos."
            )
        else:
            print("A rede não retornou dentro do tempo limite.")

        # Aguarda a conexão estabilizar antes da nova medição
        time.sleep(3)

        # Coleta os dados depois do teste
        info_after = get_network_info()
        info_after["latency_ms"] = measure_latency()
        info_after["reconnection_time_s"] = reconnection_time
        info_after["phase"] = "after"

        # Salva a segunda coleta no CSV
        save_network_data(info_after)

        print("\n--- REDE MÓVEL APÓS O TESTE ---")
        for key, value in info_after.items():
            print(f"{key}: {value}")


    print("\nRegistro salvo em reports/network_log.csv")
    print("==============================\n")
    generate_html_report()
    print("Relatório HTML gerado em reports/network_report.html")

if __name__ == "__main__":
    main()
