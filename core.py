import collections.abc
from typing import Any, Callable, TypeVar, Generic, Dict, Union, List

T = TypeVar("T")

class Omnichain(Generic[T]):
    """
    A recursive attribute navigator for deeply nested object structures.

    This utility allows accessing nested properties and dictionary keys 
    through a unified dot-notation bridge, wrapping non-primitive results 
    recursively to maintain the chain.
    """

    def __init__(self, data: T) -> None:
        self._data: T = data

    def __getattr__(self, key: str) -> Union["Omnichain[Any]", Any]:
        """
        Resolves nested attributes or dictionary keys into a new Omnichain instance.

        Args:
            key: The attribute name or dictionary key to retrieve.

        Returns:
            An Omnichain wrapping the found value if it is a container, 
            otherwise the raw primitive value.
        """
        try:
            if isinstance(self._data, dict):
                val = self._data[key]
            else:
                val = getattr(self._data, key)
        except (KeyError, AttributeError, TypeError):
            raise AttributeError(f"Property '{key}' not found on {type(self._data)}")

        if isinstance(val, (dict, list)) or hasattr(val, "__dict__"):
            return Omnichain(val)
        return val

    def unwrap(self) -> T:
        """
        Returns the raw underlying data currently held by the wrapper.
        """
        return self._data

    def execute(self, *args: Any, **kwargs: Any) -> Any:
        """
        Invokes the underlying data as a function if it is callable.

        Args:
            *args: Positional arguments for the call.
            **kwargs: Keyword arguments for the call.

        Returns:
            The result of the call or the raw data if not callable.
        """
        if isinstance(self._data, collections.abc.Callable):
            return self._data(*args, **kwargs)
        return self._data