SEVERITIES = ("low", "medium", "high", "critical")

def validate(record):
    return record.get("severity") in SEVERITIES
