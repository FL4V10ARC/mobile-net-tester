from mobile_tester.adb import ADBClient
from conftest import requires_device


@requires_device
def test_adb_connection():
    adb = ADBClient()

    devices = adb.devices()

    assert "List of devices attached" in devices


@requires_device
def test_device_model():
    adb = ADBClient()

    model = adb.get_model()

    assert model is not None
    assert model.strip() != ""


@requires_device
def test_android_version():
    adb = ADBClient()

    version = adb.get_android_version()

    assert version is not None
    assert version.strip() != ""
