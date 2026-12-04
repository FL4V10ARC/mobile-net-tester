from types import SimpleNamespace
import mobile_tester.connectivity as connectivity


def test_check_internet_success(monkeypatch):
    monkeypatch.setattr(
        connectivity.subprocess,
        "run",
        lambda *args, **kwargs: SimpleNamespace(returncode=0)
    )

    assert connectivity.check_internet() is True


def test_check_internet_failure(monkeypatch):
    monkeypatch.setattr(
        connectivity.subprocess,
        "run",
        lambda *args, **kwargs: SimpleNamespace(returncode=1)
    )

    assert connectivity.check_internet() is False
