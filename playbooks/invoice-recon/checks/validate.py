def validate(record):
    return bool(record.get("invoice_id")) and record.get("total") is not None
