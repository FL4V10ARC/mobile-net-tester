
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX_LINE 1024

int main(int argc, char *argv[]) {
    const char *filename = argc > 1
        ? argv[1]
        : "reports/network_log.csv";

    FILE *file = fopen(filename, "r");

    if (file == NULL) {
        perror("Erro ao abrir o arquivo CSV");
        return 1;
    }

    char line[MAX_LINE];

    double latency_sum = 0;
    double latency_min = 0;
    double latency_max = 0;
    double rsrp_sum = 0;

    int latency_count = 0;
    int rsrp_count = 0;
    int records = 0;

    /* Ignora o cabeçalho do CSV. */
    if (fgets(line, sizeof(line), file) == NULL) {
        printf("Arquivo CSV vazio.\n");
        fclose(file);
        return 0;
    }

    while (fgets(line, sizeof(line), file) != NULL) {
        char *fields[16];
        int count = 0;

        line[strcspn(line, "\r\n")] = '\0';

        char *p = line;
        fields[count++] = p;

        while (*p != '\0' && count < 16) {
            if (*p == ',') {
                *p = '\0';
                fields[count++] = p + 1;
           }
           p++;
        }

        if (count < 8) {
            continue;
        }

        records++;

        /* RSRP está na coluna 5 (índice 4). */
        if (fields[4][0] != '\0') {
            double rsrp = atof(fields[4]);
            rsrp_sum += rsrp;
            rsrp_count++;
        }

        /* Latência está na coluna 8 (índice 7). */
        if (fields[7][0] != '\0') {
            double latency = atof(fields[7]);

            if (latency_count == 0) {
                latency_min = latency;
                latency_max = latency;
            } else {
                if (latency < latency_min) {
                    latency_min = latency;
                }

                if (latency > latency_max) {
                    latency_max = latency;
                }
            }

            latency_sum += latency;
            latency_count++;
        }
    }

    fclose(file);

    printf("\n===== MOBILE NET TESTER - ANALISADOR C =====\n");
    printf("Registros analisados: %d\n", records);

    if (latency_count > 0) {
        printf("\n--- LATENCIA ---\n");
        printf("Media: %.2f ms\n", latency_sum / latency_count);
        printf("Minima: %.2f ms\n", latency_min);
        printf("Maxima: %.2f ms\n", latency_max);
    } else {
        printf("\nNenhuma latencia disponivel.\n");
    }

    if (rsrp_count > 0) {
        printf("\n--- SINAL RSRP ---\n");
        printf("Media: %.2f dBm\n", rsrp_sum / rsrp_count);
    } else {
        printf("\nNenhum valor RSRP disponivel.\n");
    }

    printf("\n============================================\n");

    return 0;
}
