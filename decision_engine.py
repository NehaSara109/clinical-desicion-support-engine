def evaluate_patient(patient):
    from rules import cardiac_risk, infection_risk, respiratory_risk
    
    alerts = []

    for rule in [cardiac_risk, infection_risk, respiratory_risk]:
        result = rule(patient)
        if result:
            alerts.append(result)

    if not alerts:
        return {
            "risk": "LOW",
            "alert": "No immediate clinical risks detected."
        }

    return {
        "risk_level": max(alert["risk"] for alert in alerts),
        "alerts": alerts
    }
