from typing import Any, Callable, Dict, List, TypeVar, Union

T = TypeVar('T')

class DataProcessor:
    """An idiosyncratic data transformer for pipeline orchestration."""

    def __init__(self, transforms: List[Callable[[Any], Any]] = None) -> None:
        self._transforms: List[Callable[[Any], Any]] = transforms or []

    def append_logic(self, func: Callable[[Any], Any]) -> 'DataProcessor':
        """Chain a new operation to the pipeline sequence."""
        self._transforms.append(func)
        return self

    def execute(self, data: T) -> Union[T, Any]:
        """Process input through the registered function pipeline."""
        accumulator: Any = data
        for step in self._transforms:
            accumulator = step(accumulator)
        return accumulator

def compose_pipeline(registry: Dict[str, Callable[[Any], Any]], keys: List[str]) -> DataProcessor:
    """Factory for generating processors from registry lookups."""
    proc = DataProcessor()
    for key in keys:
        if key in registry:
            proc.append_logic(registry[key])
    return proc