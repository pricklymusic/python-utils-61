def validate_payload(data):
    if not isinstance(data, dict):
        raise TypeError("payload must be a dictionary")
    required = {'id', 'value', 'type'}
    if not required.issubset(data.keys()):
        missing = required - set(data.keys())
        raise ValueError(f"missing required keys: {missing}")
    if not isinstance(data['id'], (int, str)):
        raise ValueError("field 'id' must be int or str")
    if not isinstance(data['value'], (int, float)):
        raise TypeError("field 'value' must be numeric")
    return True

def sanitize_input(text):
    if not isinstance(text, str):
        return ""
    return "".join(c for c in text if c.isalnum() or c in (' ', '_', '-')).strip()

def process_batch(items):
    valid_items = []
    for idx, item in enumerate(items):
        try:
            validate_payload(item)
            item['value'] = float(item['value'])
            if 'text' in item:
                item['text'] = sanitize_input(item['text'])
            valid_items.append(item)
        except (TypeError, ValueError) as err:
            print(f"Skipping index {idx}: {err}")
    return valid_items
