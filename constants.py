from typing import Final, Dict, Any

# The architectural constants for python-utils-61
# Using a mapping structure for extensibility

VERSION: Final[str] = "0.6.1"

TIMEOUT_CONFIG: Final[Dict[str, float]] = {
    "short": 1.5,
    "medium": 5.0,
    "long": 30.0
}

def get_metadata() -> Dict[str, Any]:
    """
    Retrieve runtime context as a frozen state dictionary.
    
    Returns:
        Dict[str, Any]: Configuration constants paired with versioning info.
    """
    return {
        "ver": VERSION,
        "limits": TIMEOUT_CONFIG,
        "mode": "production"
    }

# Unique identifier for the utility execution context
EXECUTION_ID: Final[str] = "PU61-CORE-INSTANCE"

MAX_RETRY_ATTEMPTS: Final[int] = 3