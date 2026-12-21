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

def test_run_airplane_mode_cycle(monkeypatch):
    airplane_calls = []
    mobile_data_calls = []

    monkeypatch.setattr(
        connectivity,
        "get_airplane_mode_state",
        lambda: False
    )
    monkeypatch.setattr(
        connectivity,
        "get_mobile_data_state",
        lambda: True
    )
    monkeypatch.setattr(
        connectivity,
        "set_airplane_mode",
        lambda enabled: airplane_calls.append(enabled)
    )
    monkeypatch.setattr(
        connectivity,
        "set_mobile_data",
        lambda enabled: mobile_data_calls.append(enabled)
    )
    monkeypatch.setattr(
        connectivity.time,
        "sleep",
        lambda seconds: None
    )
    monkeypatch.setattr(
        connectivity,
        "wait_for_reconnection",
        lambda timeout: 3.5
    )

    elapsed = connectivity.run_airplane_mode_cycle()

    assert airplane_calls == [True, False]
    assert mobile_data_calls == [True]
    assert elapsed == 3.5


def test_run_mobile_data_cycle(monkeypatch):
    mobile_data_calls = []

    monkeypatch.setattr(
        connectivity,
        "get_airplane_mode_state",
        lambda: False
    )
    monkeypatch.setattr(
        connectivity,
        "get_mobile_data_state",
        lambda: True
    )
    monkeypatch.setattr(
        connectivity,
        "set_mobile_data",
        lambda enabled: mobile_data_calls.append(enabled)
    )
    monkeypatch.setattr(
        connectivity.time,
        "sleep",
        lambda seconds: None
    )
    monkeypatch.setattr(
        connectivity,
        "wait_for_reconnection",
        lambda timeout: 3.5
    )

    elapsed = connectivity.run_mobile_data_cycle()

    assert mobile_data_calls == [False, True]
    assert elapsed == 3.5


def test_set_airplane_mode(monkeypatch):
    calls = []

    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        lambda self, command: calls.append(command)
    )

    connectivity.set_airplane_mode(True)
    connectivity.set_airplane_mode(False)

    assert calls == [
        ["shell", "cmd", "connectivity", "airplane-mode", "enable"],
        ["shell", "cmd", "connectivity", "airplane-mode", "disable"]
    ]


def test_set_mobile_data(monkeypatch):
    calls = []

    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        lambda self, command: calls.append(command)
    )

    connectivity.set_mobile_data(True)
    connectivity.set_mobile_data(False)

    assert calls == [
        ["shell", "svc", "data", "enable"],
        ["shell", "svc", "data", "disable"]
    ]


def test_get_airplane_mode_state_enabled(monkeypatch):
    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        lambda self, command: "1"
    )

    assert connectivity.get_airplane_mode_state() is True


def test_get_mobile_data_state_enabled(monkeypatch):
    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        lambda self, command: "1"
    )

    assert connectivity.get_mobile_data_state() is True


def test_get_airplane_mode_state_disabled(monkeypatch):
    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        lambda self, command: "0"
    )

    assert connectivity.get_airplane_mode_state() is False


def test_get_mobile_data_state_disabled(monkeypatch):
    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        lambda self, command: "0"
    )

    assert connectivity.get_mobile_data_state() is False


def test_set_airplane_mode_enable_command(monkeypatch):
    commands = []

    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        lambda self, command: commands.append(command)
    )

    connectivity.set_airplane_mode(True)

    assert commands == [[
        "shell", "cmd", "connectivity",
        "airplane-mode", "enable"
    ]]


def test_set_airplane_mode_disable_command(monkeypatch):
    commands = []

    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        lambda self, command: commands.append(command)
    )

    connectivity.set_airplane_mode(False)

    assert commands == [[
        "shell", "cmd", "connectivity",
        "airplane-mode", "disable"
    ]]


def test_set_mobile_data_enable_command(monkeypatch):
    commands = []

    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        lambda self, command: commands.append(command)
    )

    connectivity.set_mobile_data(True)

    assert commands == [[
        "shell", "svc", "data", "enable"
    ]]


def test_set_mobile_data_disable_command(monkeypatch):
    calls = []

    monkeypatch.setattr(
        connectivity.ADBClient,
        "execute",
        lambda self, command: calls.append(command)
    )

    connectivity.set_mobile_data(False)

    assert calls == [
        ["shell", "svc", "data", "disable"]
    ]


def test_run_airplane_mode_cycle_stops_if_airplane_is_active(monkeypatch):
    monkeypatch.setattr(
        connectivity,
        "get_airplane_mode_state",
        lambda: True
    )
    monkeypatch.setattr(
        connectivity,
        "get_mobile_data_state",
        lambda: True
    )

    with pytest.raises(RuntimeError):
        connectivity.run_airplane_mode_cycle()


def test_run_airplane_mode_cycle_restores_mobile_data_enabled(monkeypatch):
    states = []

    monkeypatch.setattr(
        connectivity,
        "get_airplane_mode_state",
        lambda: False
    )
    monkeypatch.setattr(
        connectivity,
        "get_mobile_data_state",
        lambda: True
    )
    monkeypatch.setattr(
        connectivity,
        "set_airplane_mode",
        lambda enabled: None
    )
    monkeypatch.setattr(
        connectivity,
        "set_mobile_data",
        lambda enabled: states.append(enabled)
    )
    monkeypatch.setattr(
        connectivity.time,
        "sleep",
        lambda seconds: None
    )
    monkeypatch.setattr(
        connectivity,
        "wait_for_reconnection",
        lambda timeout: 3.5
    )

    elapsed = connectivity.run_airplane_mode_cycle()

    assert states == [True]
    assert elapsed == 3.5


def test_run_airplane_mode_cycle_restores_mobile_data_if_airplane_restore_fails(monkeypatch):
    mobile_data_calls = []

    def simulate_airplane_failure(enabled):
        if enabled is False:
            raise RuntimeError("Falha ao restaurar modo avião")

    monkeypatch.setattr(
        connectivity,
        "get_airplane_mode_state",
        lambda: False
    )
    monkeypatch.setattr(
        connectivity,
        "get_mobile_data_state",
        lambda: True
    )
    monkeypatch.setattr(
        connectivity,
        "set_airplane_mode",
        simulate_airplane_failure
    )
    monkeypatch.setattr(
        connectivity,
        "set_mobile_data",
        lambda enabled: mobile_data_calls.append(enabled)
    )
    monkeypatch.setattr(
        connectivity.time,
        "sleep",
        lambda seconds: None
    )

    with pytest.raises(RuntimeError):
        connectivity.run_airplane_mode_cycle()

    assert mobile_data_calls == [True]


def test_run_airplane_mode_cycle_stops_if_mobile_data_is_disabled(monkeypatch):
    monkeypatch.setattr(
        connectivity,
        "get_airplane_mode_state",
        lambda: False
    )
    monkeypatch.setattr(
        connectivity,
        "get_mobile_data_state",
        lambda: False
    )

    with pytest.raises(RuntimeError, match="dados móveis"):
        connectivity.run_airplane_mode_cycle()
