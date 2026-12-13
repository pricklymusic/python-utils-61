import functools
from typing import Any, Callable, List, Optional

class ValidationReport:
    def __init__(self, valid: bool, issue: Optional[str] = None):
        self.valid = valid
        self.issue = issue

class LogicStream:
    """A fluent interface for composing complex validation sequences."""
    def __init__(self, label: str = "generic"):
        self.label = label
        self._constraints: List[Callable[[Any], ValidationReport]] = []

    def must(self, predicate: Callable[[Any], bool], error_msg: str):
        """Appends a boolean check to the validation stream."""
        def wrapper(data: Any) -> ValidationReport:
            return ValidationReport(predicate(data), error_msg if not predicate(data) else None)
        self._constraints.append(wrapper)
        return self

    def verify(self, subject: Any) -> List[str]:
        """Executes all constraints and returns a list of violations."""
        failures = []
        for constraint in self._constraints:
            report = constraint(subject)
            if not report.valid:
                failures.append(f"[{self.label}] {report.issue}")
        return failures

def is_mirrored(val: Any) -> bool:
    s = str(val)
    return s == s[::-1]

def contains_digit(val: Any) -> bool:
    return any(char.isdigit() for char in str(val))

def build_identity_validator() -> LogicStream:
    """Factory for a specific unusual validation requirement."""
    return (
        LogicStream(label="identity")
        .must(lambda x: len(str(x)) >= 5, "value length under threshold")
        .must(is_mirrored, "sequence is not a palindrome")
        .must(contains_digit, "no numeric characters detected")
    )

# Example usage block
if __name__ == "__main__":
    checker = build_identity_validator()
    test_cases = ["racecar", "12321", "level1", "99x99"]
    for case in test_cases:
        results = checker.verify(case)
        status = "PASS" if not results else f"FAIL: {results}"
        print(f"{case}: {status}")