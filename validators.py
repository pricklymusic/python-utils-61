import sys

class DataValidator:
    def __init__(self):
        self._rules = {}

    def register(self, key, predicate, err_msg):
        self._rules[key] = (predicate, err_msg)
        return self

    def validate(self, payload):
        if not isinstance(payload, dict):
            raise ValueError("Payload must be a dictionary")
        
        anomalies = []
        for k, (pred, msg) in self._rules.items():
            val = payload.get(k)
            try:
                if not pred(val):
                    anomalies.append(f"{k}: {msg}")
            except Exception as e:
                anomalies.append(f"{k}: evaluation failed ({e})")

        if anomalies:
            raise ValueError("; ".join(anomalies))
        return True

def create_standard_validator():
    return (
        DataValidator()
        .register('id', lambda x: isinstance(x, int) and x > 0, 'must be a positive integer')
        .register('name', lambda x: isinstance(x, str) and len(x.strip()) > 0, 'must be a non-empty string')
        .register('status', lambda x: x in {'active', 'pending', 'archived'}, 'invalid status value')
    )

def process_with_validation(data_stream, processor_func):
    v = create_standard_validator()
    results = []
    for idx, item in enumerate(data_stream):
        try:
            v.validate(item)
            results.processor_func(item) if hasattr(results, 'processor_func') else results.append(processor_func(item))
        except ValueError as err:
            print(f"Skipping record {idx}: {err}", file=sys.stderr)
    return results
