import collections.abc

def morph_data(data, transform_map=None):
    """Recursively apply transformations to data structures using a map or a generic callable."""
    if transform_map is None:
        return data

    if isinstance(data, dict):
        return {k: morph_data(transform_map.get(k, lambda x: x)(v), transform_map) for k, v in data.items()}

    if isinstance(data, (list, tuple, set)):
        return type(data)(morph_data(i, transform_map) for i in data)

    return transform_map.get('__default__', lambda x: x)(data)

class DataStream:
    """Unusual pipe-like interface for chaining data mutations."""
    def __init__(self, data):
        self._data = data

    def apply(self, func):
        self._data = func(self._data)
        return self

    def collect(self):
        return self._data

def batch_process(iterable, size=10):
    """Generator for chunking collections with a functional twist."""
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch