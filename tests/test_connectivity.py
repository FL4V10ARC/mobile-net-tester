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


def test_wait_for_reconnection_success(monkeypatch):
    monkeypatch.setattr(
        connectivity,
        "get_network_info",
        lambda: {"data_state": "IN_SERVICE"}
    )

    elapsed = connectivity.wait_for_reconnection(
        timeout=5,
        interval=1
    )

    assert elapsed is not None
    assert elapsed >= 0


def test_wait_for_reconnection_timeout(monkeypatch):
    monkeypatch.setattr(
        connectivity,
        "get_network_info",
        lambda: {"data_state": "OUT_OF_SERVICE"}
    )

    monkeypatch.setattr(
        connectivity.time,
        "sleep",
        lambda interval: None
    )

    elapsed = connectivity.wait_for_reconnection(
        timeout=1,
        interval=0.5
    )

    assert elapsed is None
