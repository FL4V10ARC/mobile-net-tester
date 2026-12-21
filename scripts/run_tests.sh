#!/bin/bash


set -e
cd "$(dirname "$0")/.."

echo "================================"
echo " MOBILE NET TESTER - TESTES"
echo "================================"

source .venv/bin/activate

pytest -v

echo "================================"
echo " EXECUCAO FINALIZADA"
echo "================================"
