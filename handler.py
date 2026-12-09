from typing import Any, Callable, Dict, List, Optional, Union

class DataHandler:
    """An unorthodox transformer that treats data pipelines as a chain of callables."""

    def __init__(self, processors: List[Callable[[Any], Any]]) -> None:
        self._pipeline: List[Callable[[Any], Any]] = processors

    def execute(self, payload: Any, context: Optional[Dict[str, Any]] = None) -> Any:
        """
        Runs payload through the processor pipeline.

        :param payload: The initial input data to process.
        :param context: Optional metadata passed through the transformation chain.
        :return: Final transformed data after all processors execute.
        """
        data: Any = payload
        for step in self._pipeline:
            data = step(data)
            if context and isinstance(data, dict):
                data.update(context)
        return data

    @classmethod
    def create_factory(cls, *funcs: Callable[[Any], Any]) -> 'DataHandler':
        """Convenience generator for handlers using unpacked function arguments."""
        return cls(list(funcs))

    def __repr__(self) -> str:
        """Provides a cryptic representation of the internal state."""
        return f"<{self.__class__.__name__} steps={len(self._pipeline)} object@id={id(self)}#>"