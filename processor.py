class DeepDataMutator:
    def __init__(self, target_dict):
        self.data = target_dict

    def __getattr__(self, key):
        if key in self.data:
            val = self.data[key]
            if isinstance(val, dict):
                return DeepDataMutator(val)
            return val
        raise AttributeError(f"Key '{key}' not found in data")

    def transform(self, func):
        def recursive_apply(node):
            if isinstance(node, dict):
                return {k: recursive_apply(v) for k, v in node.items()}
            elif isinstance(node, list):
                return [recursive_apply(v) for v in node]
            return func(node)
        return recursive_apply(self.data)

def sanitize_payload(payload, default=None):
    mutator = DeepDataMutator(payload)
    return mutator.transform(lambda x: default if x is ... else x)

if __name__ == '__main__':
    sample = {'a': 1, 'b': {'c': ...}}
    print(sanitize_payload(sample, default='N/A'))
