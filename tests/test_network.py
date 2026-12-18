from mobile_tester.network import get_network_info
from conftest import requires_device


@requires_device
def test_network_info_returns_dictionary():
    info = get_network_info()
    assert isinstance(info, dict)


@requires_device
def test_network_metrics_are_valid():
    info = get_network_info()

    for metric in ["rsrp", "rsrq", "rssnr"]:
        assert metric in info
        assert info[metric] is None or isinstance(
            info[metric], (int, float)
        )


@requires_device
def test_network_technology_is_identified():
    info = get_network_info()

    assert isinstance(info["technology"], str)
    assert info["technology"].strip() != ""
