# Mobile Net Tester

Mini framework de testes automatizados para análise de conectividade e qualidade de redes móveis em dispositivos Android.

O projeto utiliza Python e Android Debug Bridge (ADB) para coletar informações da rede móvel, analisar métricas de sinal, medir latência e registrar resultados em relatórios. Também possui um analisador estatístico desenvolvido em C.

## Funcionalidades

- Identificação do dispositivo Android.
- Identificação da operadora e tecnologia de rede.
- Coleta de métricas de sinal:
  - RSRP
  - RSRQ
  - RSSNR (SINR)
- Classificação da qualidade do sinal.
- Teste de conectividade com a internet.
- Medição de latência utilizando o dispositivo Android.
- Registro histórico em CSV.
- Geração de relatórios HTML.
- Testes automatizados com Pytest.
- Script Bash para execução dos testes.
- Analisador em C para cálculo de estatísticas de latência e sinal.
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
- Makefile
- Linux / WSL Ubuntu

## Estrutura do projeto

```text
mobile-net-tester/
├── c_analyzer/
│   ├── analyzer.c
│   └── Makefile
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
│   ├── helpers.py
│   ├── test_adb.py
│   ├── test_connectivity.py
│   ├── test_network.py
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

## Instalação

Clone o repositório:

```bash
git clone https://github.com/FL4V10ARC/mobile-net-tester.git
cd mobile-net-tester
```

Crie e ative o ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Executando o projeto

Conecte o dispositivo Android via USB e confirme a conexão:

```bash
adb devices
```

Execute a coleta:

```bash
PYTHONPATH=src python main.py
```

Os dados serão armazenados em `reports/`, incluindo o histórico CSV e o relatório HTML.

## Executando os testes

Utilize o script Bash:

```bash
./scripts/run_tests.sh
```

Ou execute diretamente:

```bash
pytest -v
```

## Analisador estatístico em C

O projeto possui um analisador desenvolvido em C para processar os dados registrados no CSV.

Para compilar e executar:

```bash
make -C c_analyzer run
```

O analisador apresenta:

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
