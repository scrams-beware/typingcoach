# === Stage 21: Аномальные значения ===
# Project: TypingCoach
from statistics import mean


def is_outlier(value, data):
    if not data:
        return False
    if value not in data:
        return True
    if len(data) < 4:
        return False
    m = mean(data)
    spread = max(data) - min(data)
    if spread == 0:
        return False
    return abs(value - m) > spread


def detect_anomalies(field_name, record):
    values = [record[f"{field_name}_value"] for record in record["values"]]
    if not values:
        return []
    anomalies = []
    for record, value in zip(record["values"], values):
        if is_outlier(value, values):
            anomalies.append({
                "record_id": record["id"],
                "field_name": field_name,
                "value": value,
            })
    return anomalies
