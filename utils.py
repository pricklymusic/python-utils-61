from typing import Any, Dict, List, Union, Callable

def squeeze(data: Union[Dict, List], joiner: str = ".") -> Dict[str, Any]:
    """Flattens a complex nested structure into a single-level dictionary."""
    flat_map = {}

    def walk(node: Any, path: List[str]):
        if isinstance(node, dict):
            for k, v in node.items():
                walk(v, path + [str(k)])
        elif isinstance(node, (list, tuple)):
            for i, v in