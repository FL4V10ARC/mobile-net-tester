# Mobile Net Tester

Mini framework de testes automatizados para análise de conectividade e qualidade de redes móveis em dispositivos Android.

O projeto utiliza Python e Android Debug Bridge (ADB) para coletar informações da rede móvel, analisar métricas de sinal, medir latência e tempo de reconexão, além de registrar os resultados em relatórios CSV e HTML.

Também possui um analisador estatístico desenvolvido em C para processar os dados coletados.

## Funcionalidades

- Identificação do dispositivo Android.
- Identificação da operadora e tecnologia de rede.
- Coleta de métricas de sinal:
  - RSRP.
  - RSRQ.
  - RSSNR (SINR).
- Classificação da qualidade do sinal.
- Verificação de conectividade com a internet.
- Medição de latência.
- Teste de reconexão após desativação do modo avião.
- Teste de reconexão após desativação dos dados móveis.
- Coleta de métricas antes e depois dos testes de conectividade.
- Medição do tempo de reconexão.
- Registro das etapas `before` e `after` no histórico CSV.
- Comparação dos resultados antes e depois no relatório HTML.
- Geração de relatórios HTML.
- Testes automatizados com Pytest.
- Script Bash para execução dos testes.
- Analisador estatístico em C.
- Makefile para compilação e execução do analisador.

## Tecnologias utilizadas

- Python
- C
- GCC
- Android Debug Bridge (ADB)
- Pytest
- CSV
- HTML
- Bash
- GNU Make
- Linux / WSL Ubuntu

## Estrutura do projeto

```text
mobile-net-tester/
├── c_analyzer/
│   ├── analyzer.c
│   └── Makefile
├── docs/
│   └── images/
│       ├── tests.png
│       └── network-report.png
├── src/
│   └── mobile_tester/
│       ├── __init__.py
│       ├── adb.py
│       ├── connectivity.py
│       ├── logger.py
│       ├── metrics.py
│       ├── network.py
│       ├── report.py
│       └── signal.py
├── tests/
│   ├── conftest.py
│   ├── test_adb.py
│   ├── test_connectivity.py
│   ├── test_network.py
│   ├── test_report.py
│   └── test_signal.py
├── scripts/
│   └── run_tests.sh
├── reports/
├── main.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Requisitos

- Python 3.10 ou superior.
- Android Debug Bridge (ADB).
- GCC.
- GNU Make.
- Dispositivo Android com depuração USB ativada.
- Linux ou WSL Ubuntu.

O ADB deve estar instalado e disponível no PATH do sistema.

## Instalação

Clone o repositório:

```bash
git clone https://github.com/FL4V10ARC/mobile-net-tester.git
cd mobile-net-tester
```

Crie o ambiente virtual:

```bash
python3 -m venv .venv
```

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Configuração do dispositivo Android

Conecte o dispositivo Android ao computador utilizando um cabo USB.

Ative as opções de desenvolvedor e a depuração USB no dispositivo.

Verifique se o ADB reconhece o aparelho:

```bash
adb devices
```

Autorize a conexão de depuração USB no celular, caso seja solicitado.

O dispositivo deverá aparecer com o estado `device`.

## Executando o projeto

Com o dispositivo conectado e o ambiente virtual ativado, execute:

```bash
PYTHONPATH=src python main.py
```

O sistema identifica o dispositivo, coleta as informações da rede e apresenta as opções de teste de conectividade.

Os resultados são armazenados no diretório `reports/`, incluindo:

- `network_log.csv`: histórico das medições.
- `network_report.html`: relatório visual das coletas.

## Fluxo dos testes de conectividade

Ao executar o projeto, o usuário pode escolher entre três opções:

- **Modo avião:** ativa e desativa temporariamente o modo avião para avaliar a reconexão da rede.
- **Dados móveis:** desativa e restaura os dados móveis para avaliar a reconexão.
- **Não executar teste:** realiza apenas a coleta das informações da rede.

Quando um teste de conectividade é executado, o sistema:

1. Coleta as métricas iniciais da rede (`before`).
2. Executa o teste selecionado.
3. Aguarda a reconexão da rede.
4. Aguarda a estabilização da conexão.
5. Coleta novamente as métricas (`after`).
6. Registra os resultados no histórico CSV.
7. Atualiza o relatório HTML com a comparação entre as duas etapas.

**Atenção:** os testes de conectividade podem interromper temporariamente a conexão do dispositivo. Evite executá-los quando estiver dependendo de chamadas ou dados móveis.

## Métricas registradas

| Métrica | Descrição |
|---|---|
| Operadora | Identificação da operadora móvel |
| Tecnologia | Tecnologia de rede identificada |
| RSRP | Potência do sinal recebido |
| RSRQ | Qualidade do sinal recebido |
| RSSNR | Relação sinal-ruído |
| Latência | Tempo de resposta da conexão |
| Tempo de reconexão | Tempo necessário para a rede voltar ao estado esperado |
| Qualidade do sinal | Classificação das métricas coletadas |

Quando o Android não disponibiliza determinada métrica, o sistema registra o valor como indisponível, sem inventar resultados.

## Executando os testes automatizados

Utilize o script Bash:

```bash
./scripts/run_tests.sh
```

Ou execute diretamente com Pytest:

```bash
pytest -v
```

O projeto possui testes para:

- Comunicação com o ADB.
- Identificação do dispositivo.
- Coleta e interpretação das informações da rede.
- Verificação de conectividade.
- Medição de latência.
- Testes de reconexão.
- Controle do modo avião e dos dados móveis.
- Classificação da qualidade do sinal.
- Geração e comparação dos relatórios HTML.

**Resultado da última execução:** 32 testes aprovados.

Os testes automatizados utilizam simulações para validar a lógica do sistema e não significam que todos os cenários foram executados fisicamente em um dispositivo.

## Demonstração

### Execução dos testes automatizados

Os testes automatizados são executados utilizando Pytest.

![Testes automatizados](docs/images/tests.png)

### Relatório HTML

O relatório apresenta o histórico das medições e a comparação das métricas antes e depois dos testes de conectividade.

![Relatório HTML](docs/images/network-report.png)

## Analisador estatístico em C

O projeto possui um analisador desenvolvido em C para processar os dados registrados no CSV.

Para compilar e executar:

```bash
make -C c_analyzer run
```

O analisador apresenta estatísticas como:

- Quantidade de registros analisados.
- Latência média.
- Latência mínima.
- Latência máxima.
- Média do sinal RSRP.

Para remover o executável compilado:

```bash
make -C c_analyzer clean
```

## Objetivo

Projeto desenvolvido para praticar automação de testes, integração com dispositivos Android, análise de redes móveis e desenvolvimento de ferramentas de diagnóstico utilizando Python e C.

## Autor

**Flávio Carvalho**

GitHub: [@FL4V10ARC](https://github.com/FL4V10ARC)

Repositório: [Mobile Net Tester](https://github.com/FL4V10ARC/mobile-net-tester)
