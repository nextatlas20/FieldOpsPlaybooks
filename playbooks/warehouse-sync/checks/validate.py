def validate(record):
    return isinstance(record.get("quantity"), int) and record["quantity"] >= 0
