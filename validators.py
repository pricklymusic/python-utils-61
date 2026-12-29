def validate_structure(data, schema):
    if not isinstance(data, type(schema)):
        raise TypeError(f"Expected {type(schema)}, got {type(data)}")
    if isinstance(schema, dict):
        for key, sub_schema in schema.items():
            if key not in data:
                raise KeyError(f"Missing required key: {key}")
            validate_structure(data[key], sub_schema)
    elif isinstance(schema, list):
        if schema and data:
            for item in data:
                validate_structure(item, schema[0])
    return True

def sanitize_payload(payload):
    if isinstance(payload, str):
        return ''.join(c for c in payload if ord(c) < 127)
    elif isinstance(payload, dict):
        return {str(k): sanitize_payload(v) for k, v in payload.items()}
    elif isinstance(payload, list):
        return [sanitize_payload(i) for i in payload]
    return payload

class DataValidator:
    def __init__(self, schema):
        self.schema = schema

    def __call__(self, func):
        def wrapper(*args, **kwargs):
            validated_args = [sanitize_payload(arg) for arg in args]
            for arg in validated_args:
                validate_structure(arg, self.schema)
            return func(*args, **kwargs)
        return wrapper
