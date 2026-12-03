"""Nova PM SDS011 Reader module.

https://www.amazon.com/SDS011-Quality-Detection-Conditioning-Monitor/dp/B07FSDMRR5
"""

import time

from . import AqiRead, ReaderStatus, ReaderException
import serial
from typing import Union, Callable
from sds011lib import SDS011QueryReader
from statistics import mean


class OpinionatedReader:
    """NOVA PM SDS011 Reader."""

    def __init__(
        self,
        reader: SDS011QueryReader,
        on_status_change: Callable[[ReaderStatus], None],
        warm_up_secs: int = 15,
        iterations: int = 5,
        sleep_time: int = 3,
    ):
        """Create the device."""
        #if isinstance(ser_dev, str):
        #    ser_dev = serial.Serial(ser_dev, timeout=2)

        self.reader = reader

        self.on_status_change = on_status_change

        # Initial the reader to be in the mode we want.
        self.reader.wake()
        self.reader.set_working_period(0)

        self.warm_up_secs = warm_up_secs
        self.iterations = iterations
        self.sleep_time = sleep_time

        self._change_state(ReaderStatus.IDLE)

    def read(self) -> AqiRead:
        """Read from the device."""
        try:
            self.reader.wake()
            self._change_state(ReaderStatus.WARM_UP)
            time.sleep(self.warm_up_secs)
            self._change_state(ReaderStatus.READING)
            pm25_reads = []
            pm10_reads = []
            for x in range(0, self.iterations):
                time.sleep(self.sleep_time)
                result = self.reader.query()
                pm25_reads.append(result.pm25)
                pm10_reads.append(result.pm10)
            self.reader.sleep()
            self._change_state(ReaderStatus.IDLE)
            return AqiRead(
                pmtwofive=round(mean(pm25_reads), 2), pmten=round(mean(pm10_reads), 2)
            )
        except Exception as e:
            self.reader.sleep()
            raise ReaderException(e)

    def _change_state(self, status: ReaderStatus) -> None:
        self.on_status_change(status)
