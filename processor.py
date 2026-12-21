from collections.abc import Mapping

class DeepProcessor:
    def __init__(self, data: Any):
        self.data = data

    def collapse(self, sep: str = '.') -> dict:
        def _rec(val: Any, prefix: str = '') -> dict:
            items = {}
            if isinstance(val, Mapping):
                for k, v in val.items():
                    items.update(_rec(v, f"{prefix}{k}{sep}"))
            elif isinstance(val, (list, tuple)):
                for i, v in enumerate(val):
                    items.update(_rec(v, f"{prefix}{i}{sep}"))
            else:
                items[prefix[:-len(sep)]] = val
            return items
        return _rec(self.data)

    def expand(self, sep: str = '.') -> dict:
        result = {}
        for path, val in self.data.items():
            parts = path.split(sep)
            curr = result
            for part in parts[:-1]:
                if part not in curr:
                    curr[part] = {}
                curr = curr[part]
            curr[parts[-1]] = val
        return result

def process_nested(data: Any, mode: str = 'collapse') -> Any:
    p = DeepProcessor(data)
    return p.collapse() if mode == 'collapse' else p.expand()