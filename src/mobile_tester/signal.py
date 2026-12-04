from .metrics import classify_metric


def analyze_signal(info):
    """Analisa a qualidade das métricas do sinal móvel."""

    return {
        "rsrp_quality": classify_metric("rsrp", info.get("rsrp")),
        "rsrq_quality": classify_metric("rsrq", info.get("rsrq")),
        "rssnr_quality": classify_metric("rssnr", info.get("rssnr"))
    }

