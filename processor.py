from collections.abc import Mapping

class DeepProcessor:
    def __init__(self, data: Any):
        self.data = data

    def collapse(self, sep: str = '.') -> dict:
        def _flatten(node: Any, prefix: str = '') -> dict:
            result = {}
            items = node.items() if isinstance(node, Mapping) else enumerate(node)
            for key, val in items:
                new_key = f"{prefix}{sep}{key}" if prefix else str(key)
                if isinstance(val, (Mapping, list, tuple)) and val:
                    result.update(_flatten(val, new_key))
                else:
                    result[new_key] = val
            return result
        return _flatten(self.data)

    def mutate(self, func: callable) -> 'DeepProcessor':
        def _walk(node: Any) -> Any:
            if isinstance(node, Mapping):
                return {k: _walk(v) for k, v in node.items()}
            if isinstance(node, list):
                return [_walk(v) for v in node]
            return func(node)
        return DeepProcessor(_walk(self.data))

    def extract(self):
        return self.data

def process_data(data: Any, transformer: callable = None) -> Any:
    p = DeepProcessor(data)
    if transformer:
        p = p.mutate(transformer)
    return p.collapse()