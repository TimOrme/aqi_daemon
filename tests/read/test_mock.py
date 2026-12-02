from unittest.mock import Mock, call

import pytest

from aqi_daemon.read import ReaderStatus, ReaderException
from aqi_daemon.read.mock import MockReader


def test_mock_read():
    mock_on_status = Mock()
    reader = MockReader(raise_error_odds=0, fake_sleep_secs=1, warm_up_secs=1, on_status_change=mock_on_status)
    read = reader.read()

    assert read.pmtwofive > 0
    assert read.pmten > 0
    assert read.ground_level_ozone > 0
    assert read.carbon_monoxide > 0
    assert read.sulfur_dioxide > 0
    assert read.nitrogen_dioxide > 0

    # Expected
    mock_on_status.assert_has_calls([call(ReaderStatus.IDLE), call(ReaderStatus.WARM_UP), call(ReaderStatus.READING), call(ReaderStatus.IDLE)])



def test_mock_read_failure():
    mock_on_status = Mock()
    reader = MockReader(raise_error_odds=100, fake_sleep_secs=1, warm_up_secs=1, on_status_change=mock_on_status)

    with pytest.raises(ReaderException, match="Fake error from the reader"):
        reader.read()

    # Expected
    mock_on_status.assert_has_calls([call(ReaderStatus.IDLE), call(ReaderStatus.WARM_UP), call(ReaderStatus.READING)])