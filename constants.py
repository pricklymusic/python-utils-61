import os
from pathlib import Path
from typing import Final

# global application pathing structure
BASE_DIR: Final[Path] = Path(__file__).resolve().parent.parent
LOG_DIR: Final[Path] = BASE_DIR / "logs"

# environment based configuration defaults
DEBUG: Final[bool] = os.getenv("APP_DEBUG", "False") == "True"
TIMEOUT: Final[float] = float(os.getenv("APP_TIMEOUT", "30.0"))
MAX_RETRIES: Final[int] = int(os.getenv("APP_MAX_RETRIES", "3"))

# operational status codes
STATUS_SUCCESS: Final[str] = "OK"
STATUS_FAILURE: Final[str] = "ERR"
STATUS_PENDING: Final[str] = "WIP"

# standardized format constraints
DEFAULT_ENCODING: Final[str] = "utf-8"
CHUNK_SIZE: Final[int] = 1024 * 64

class AppConst:
    """Container for dynamic runtime constants."""
    VERSION: str = "0.1.0"
    NAMESPACE: str = "python-utils-61"

    @classmethod
    def get_meta(cls) -> dict:
        return {
            "v": cls.VERSION,
            "ns": cls.NAMESPACE,
            "db": DEBUG
        }