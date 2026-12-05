from typing import Any, Callable, Dict, List, Optional

class DataPipeline:
    """Chain-based data processing with fluent interface."""
    def __init__(self, initial_data: Any = None):
        self.data = initial_data

    def apply(self, func: Callable[[Any], Any]) -> 'DataPipeline':
        try:
            self.data = func(self.data)
        except Exception as e:
            self.data = None
            print(f"Pipeline error: {e}")
        return self

    def get(self) -> Any:
        return self.data

def clean_dict(data: Dict[str, Any]) -> Dict[str, Any]:
    """Recursive removal of falsy values from dictionaries."""
    return {
        k: clean_dict(v) if isinstance(v, dict) else v
        for k, v in data.items() if v
    }

def batch_process(items: List[Any], transform: Callable) -> List[Any]:
    """Generative processing for large data collections."""
    return [transform(item) for item in items if item is not None]

class FluentData:
    """Unusual context manager for stateful data handling."""
    def __init__(self, data: Any):
        self.data = data

    def __enter__(self):
        return self.data

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            self.data = None
        return True