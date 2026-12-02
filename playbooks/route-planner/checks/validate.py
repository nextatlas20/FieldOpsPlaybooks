def validate(record):
    return bool(record.get("stops")) and record.get("depot")
