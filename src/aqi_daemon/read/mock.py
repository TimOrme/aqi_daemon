"""Mock reader class.

Useful for testing locally, when you don't have a real reader available.
"""

import random
import logging
import time
from typing import Callable

from . import AqiRead, ReaderState, ReaderStatus, ReaderException


class MockException(ReaderException):
    pass


class MockReader:
    """Mock reader class."""

    def __init__(
        self,
        on_status_change: Callable[[ReaderStatus], None],
        fake_sleep_secs=5,
        raise_error_odds=50,
        warm_up_secs=5,
    ):
        """Create a mock reader."""
        self.on_status_change = on_status_change
        self._update_state(ReaderState(ReaderStatus.IDLE, None))
        self.fake_sleep_secs = fake_sleep_secs
        self.raise_error_odds = raise_error_odds
        self.warm_up_secs = warm_up_secs

    def read(self) -> AqiRead:
        """Read from the 'device'.

        Returns randomized data for the mock class.

        Also, randomly fails some percentage of the time.
        """
        try:
            self._update_state(ReaderState(ReaderStatus.WARM_UP, None))
            time.sleep(self.warm_up_secs)
            self._update_state(ReaderState(ReaderStatus.READING, None))
            raise_error_roll = random.randint(0, 100)
            if raise_error_roll < self.raise_error_odds:
                raise MockException("Fake error from the reader.")
            pm25: float = round(random.uniform(0.0, 500.4), 2)
            pm10: float = round(random.uniform(0.0, 300.0), 2)
            ground_level_ozone: float = round(random.uniform(0.0, 405.0), 2)
            carbon_monoxide: float = round(random.uniform(0.0, 30.5), 2)
            sulfur_dioxide: float = round(random.uniform(0.0, 605.0), 2)
            nitrogen_dioxide: float = round(random.uniform(0.0, 1250.0), 2)
            result = AqiRead(
                pmtwofive=pm25,
                pmten=pm10,
                ground_level_ozone=ground_level_ozone,
                carbon_monoxide=carbon_monoxide,
                sulfur_dioxide=sulfur_dioxide,
                nitrogen_dioxide=nitrogen_dioxide,
            )

            time.sleep(self.fake_sleep_secs)
            self._update_state(ReaderState(ReaderStatus.IDLE, None))
            return result
        except Exception as e:
            self._update_state(ReaderState(ReaderStatus.ERRORING, e))
            raise e

    def get_state(self) -> ReaderState:
        """Get the state of the reader."""
        logging.info(self.state)
        return self.state

    def _update_state(self, state: ReaderState):
        self.state = state
        self.on_status_change(state.status)
