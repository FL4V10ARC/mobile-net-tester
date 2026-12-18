import pytest
import mobile_tester.connectivity as connectivity


def test_check_internet_success(monkeypatch):
    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        lambda self, command: "1 packets transmitted, 1 received"
    )

    assert connectivity.check_internet() is True


def test_check_internet_failure(monkeypatch):
    def simulate_failure(self, command):
        raise RuntimeError("Falha no ping")

    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        simulate_failure
    )

    assert connectivity.check_internet() is False

def test_measure_latency_success(monkeypatch):
    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        lambda self, command: "64 bytes from 8.8.8.8: time=73.7 ms"
    )

    latency = connectivity.measure_latency()

    assert latency == 73.7
