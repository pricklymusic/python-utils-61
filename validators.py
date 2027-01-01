class ValidationError(Exception):
    pass

def validate_payload(data: dict, schema: dict) -> dict:
    if not isinstance(data, dict) or not isinstance(schema, dict):
        raise ValidationError("Payload and schema must be dictionaries")
    
    cleaned = {}
    anomalies = []
    
    for key, expected_type in schema.items():
        if key not in data:
            anomalies.append(f"Missing required key: {key}")
            continue
            
        val = data[key]
        if val is None:
            cleaned[key] = None
            continue
            
        if not isinstance(val, expected_type):
            try:
                cleaned[key] = expected_type(val)
            except (ValueError, TypeError):
                anomalies.append(f"Type mismatch for '{key}': expected {expected_type.__name__}, got {type(val).__name__}")
        else:
            cleaned[key] = val
            
    if anomalies:
        raise ValidationError("; ".join(anomalies))
        
    return cleaned

def safe_execute(func, *args, fallback=None, **kwargs):
    try:
        return func(*args, **kwargs)
    except (ValidationError, ValueError, TypeError) as e:
        return fallback
