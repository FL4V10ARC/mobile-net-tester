from mobile_tester.signal import analyze_signal


def test_analyze_signal_returns_dictionary():
    info = {
        "rsrp": -90,
        "rsrq": -13,
        "rssnr": 2
    }

    result = analyze_signal(info)

    assert isinstance(result, dict)


def test_analyze_signal_classifies_metrics():
    info = {
        "rsrp": -90,
        "rsrq": -13,
        "rssnr": 2
    }

    result = analyze_signal(info)

    assert result["rsrp_quality"] == "EXCELLENT"
    assert result["rsrq_quality"] == "GOOD"
    assert result["rssnr_quality"] == "FAIR"
