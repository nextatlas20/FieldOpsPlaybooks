REQUIRED_FIELDS = ("vehicle_id", "odometer")

def validate(record):
    return all(record.get(field) for field in REQUIRED_FIELDS)
