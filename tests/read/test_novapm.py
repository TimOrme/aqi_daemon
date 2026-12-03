from unittest.mock import Mock, call

import pytest
from sds011lib import SDS011QueryReader, QueryResponse

from aqi_daemon.read import ReaderStatus, ReaderException
from aqi_daemon.read.mock import MockReader
from aqi_daemon.read.novapm import OpinionatedReader


def test_read():
    mock_on_status = Mock()
    mock_reader = Mock(spec=SDS011QueryReader)
    mock_reader.query.side_effect = [
        QueryResponse(pm25=1, pm10=2, device_id=b"a"),
        QueryResponse(pm25=2, pm10=3, device_id=b"a"),
        QueryResponse(pm25=3, pm10=4, device_id=b"a")
    ]
    reader = OpinionatedReader(reader=mock_reader, iterations=3, sleep_time=1, warm_up_secs=1, on_status_change=mock_on_status)
    read = reader.read()

    assert read.pmtwofive == 2
    assert read.pmten == 3
    assert read.ground_level_ozone is None
    assert read.carbon_monoxide is None
    assert read.sulfur_dioxide is None
    assert read.nitrogen_dioxide is None

    # Expected
    mock_on_status.assert_has_calls([call(ReaderStatus.IDLE), call(ReaderStatus.WARM_UP), call(ReaderStatus.READING), call(ReaderStatus.IDLE)])



def test_read_failure():
    mock_on_status = Mock()
    mock_reader = Mock(spec=SDS011QueryReader)
    mock_reader.query.side_effect = Exception("Ruh roh")
    reader = OpinionatedReader(reader=mock_reader, iterations=3, sleep_time=1, warm_up_secs=1,
                               on_status_change=mock_on_status)

    with pytest.raises(ReaderException, match="Ruh roh"):
        reader.read()

    # Expected
    mock_on_status.assert_has_calls([call(ReaderStatus.IDLE), call(ReaderStatus.WARM_UP), call(ReaderStatus.READING)])