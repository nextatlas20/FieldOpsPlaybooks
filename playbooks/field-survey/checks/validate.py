def validate(record):
    return bool(record.get("site_id")) and record.get("visited_at")
