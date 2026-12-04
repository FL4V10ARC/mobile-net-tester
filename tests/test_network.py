
from mobile_tester.network import get_network_info


def test_network_info_returns_dictionary():
    info = get_network_info()

    assert isinstance(info, dict)


def test_network_metrics_are_valid():
    info = get_network_info()

    assert "rsrp" in info
    assert "rsrq" in info
    assert "rssnr" in info

    for metric in ["rsrp", "rsrq", "rssnr"]:
        assert info[metric] is None or isinstance(
            info[metric], (int, float)
        )


def test_network_technology_is_identified():
    info = get_network_info()

    assert info["technology"] in [
        "2G", "3G", "4G", "5G", "LTE", "NR", "Unknown"
    ]
