def cardiac_risk(patient):
    if (
        patient.age > 50 and
        "chest pain" in patient.symptoms and
        patient.systolic_bp > 140
    ):
        return {
            "risk": "HIGH",
            "alert": "Possible cardiac event. Immediate evaluation recommended."
        }
    return None

def infection_risk(patient):
    if (
        patient.temperature > 38 and
        patient.heart_rate > 100
    ):
        return {
            "risk": "MEDIUM",
            "alert": "Possible infection. Monitor vitals and consider labs."
        }
    return None

def respiratory_risk(patient):
    if "shortness of breath" in patient.symptoms:
        return {
            "risk": "MEDIUM",
            "alert": "Respiratory distress detected. Assess oxygen levels."
        }
    return None
