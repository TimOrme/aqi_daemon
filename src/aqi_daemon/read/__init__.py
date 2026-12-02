"""Reader module."""

from typing import Protocol, Optional
from dataclasses import dataclass
from enum import Enum


class ReaderStatus(Enum):
    """Enum of possible reader states."""

    IDLE = 1
    WARM_UP = 2
    READING = 3
    ERRORING = 4


@dataclass(frozen=True)
class ReaderState:
    """State of a reader.

    Used to report status and errors to the user.
    """

    status: ReaderStatus
    last_exception: Optional[Exception]


@dataclass(frozen=True)
class AqiRead:
    """A raw read from an AQI device."""

    pmtwofive: float | None = None
    pmten: float | None = None
    ground_level_ozone: float | None = None
    carbon_monoxide: float | None = None
    sulfur_dioxide: float | None = None
    nitrogen_dioxide: float | None = None


class ReaderException(Exception):
    """Exception raised when reading an AQI device."""

    pass


class Reader(Protocol):
    """Protocol for a reader.

    Hypothetically could be implemented for any number of devices.
    """

    def read(self) -> AqiRead:
        """Read from the device."""
        pass

    def get_state(self) -> ReaderState:
        """Get the state of the reader."""
        pass
