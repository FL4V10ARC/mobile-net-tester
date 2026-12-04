def classify_metric(metric, value):
    """Classifica a qualidade de uma métrica LTE."""

    if value is None:
        return "UNAVAILABLE"

    thresholds = {
        "rsrp": (-90, -100, -110),
        "rsrq": (-10, -15, -20),
        "rssnr": (20, 13, 0)
    }

    if metric not in thresholds:
        raise ValueError(f"Métrica desconhecida: {metric}")

    excellent, good, fair = thresholds[metric]

    if value >= excellent:
        return "EXCELLENT"
    elif value >= good:
        return "GOOD"
    elif value >= fair:
        return "FAIR"
    else:
        return "POOR"
