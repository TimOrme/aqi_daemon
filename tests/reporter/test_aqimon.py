from unittest.mock import MagicMock

import pytest
import requests
from requests import Response, RequestException

from aqi_daemon.reporter import ReadReport, ReaderStatus
from aqi_daemon.reporter.aqimon import AqiMonReporter


def mock_registration():
    mock_response = MagicMock(spec=Response)
    mock_response.status_code = 200
    mock_response.json.return_value = {"device_id": 3}

    return mock_response


def test_register_device_fails():
    mock_session = MagicMock(spec=requests.Session)

    mock_response = MagicMock(spec=Response)
    mock_response.raise_for_status.side_effect = Exception("Failed to register")

    mock_session.post.return_value = mock_response

    with pytest.raises(Exception) as e:
        AqiMonReporter(url="http://test.com", device_name="TEST", session=mock_session)

        assert e.value == "Failed to register"


def test_report_read():
    mock_session = MagicMock(spec=requests.Session)

    mock_response = MagicMock(spec=Response)
    mock_response.status_code = 200
    mock_response.json.return_value = {"device_id": 3}

    mock_session.post.side_effect = [mock_registration(), mock_response]

    reporter = AqiMonReporter(
        url="http://test.com", device_name="TEST", session=mock_session
    )

    reporter.report_read(
        read=ReadReport(
            pmtwofive=123.45,
            pmten=12.34,
            ground_level_ozone=1.2,
            carbon_monoxide=45.6,
            sulfur_dioxide=34.56,
            nitrogen_dioxide=78.9,
        )
    )

    mock_session.post.assert_called_with(
        "http://test.com/api/read",
        json={
            "device_id": 3,
            "pmtwofive": 123.45,
            "pmten": 12.34,
            "ground_level_ozone": 1.2,
            "carbon_monoxide": 45.6,
            "sulfur_dioxide": 34.56,
            "nitrogen_dioxide": 78.9,
        },
    )


def test_report_read_fails():
    mock_session = MagicMock(spec=requests.Session)

    mock_response = MagicMock(spec=Response)
    mock_response.raise_for_status.side_effect = RequestException("Failed response")

    mock_session.post.side_effect = [mock_registration(), mock_response]

    reporter = AqiMonReporter(
        url="http://test.com", device_name="TEST", session=mock_session
    )

    reporter.report_read(
        read=ReadReport(
            pmtwofive=123.45,
            pmten=12.34,
            ground_level_ozone=1.2,
            carbon_monoxide=45.6,
            sulfur_dioxide=34.56,
            nitrogen_dioxide=78.9,
        )
    )

    mock_session.post.assert_called_with(
        "http://test.com/api/read",
        json={
            "device_id": 3,
            "pmtwofive": 123.45,
            "pmten": 12.34,
            "ground_level_ozone": 1.2,
            "carbon_monoxide": 45.6,
            "sulfur_dioxide": 34.56,
            "nitrogen_dioxide": 78.9,
        },
    )


def test_report_status():
    mock_session = MagicMock(spec=requests.Session)

    mock_response = MagicMock(spec=Response)
    mock_response.status_code = 200
    mock_response.json.return_value = {"device_id": 3}

    mock_session.post.side_effect = [mock_registration(), mock_response]

    reporter = AqiMonReporter(
        url="http://test.com", device_name="TEST", session=mock_session
    )

    reporter.report_status(status=ReaderStatus.READING)

    mock_session.post.assert_called_with(
        "http://test.com/api/status",
        json={"device_id": 3, "status": "READING"},
    )


def test_report_status_fails():
    mock_session = MagicMock(spec=requests.Session)

    mock_response = MagicMock(spec=Response)
    mock_response.raise_for_status.side_effect = RequestException("Failed response")

    mock_session.post.side_effect = [mock_registration(), mock_response]

    reporter = AqiMonReporter(
        url="http://test.com", device_name="TEST", session=mock_session
    )

    reporter.report_status(status=ReaderStatus.READING)

    mock_session.post.assert_called_with(
        "http://test.com/api/status",
        json={"device_id": 3, "status": "READING"},
    )


def test_report_error():
    mock_session = MagicMock(spec=requests.Session)

    mock_response = MagicMock(spec=Response)
    mock_response.status_code = 200
    mock_response.json.return_value = {"device_id": 3}

    mock_session.post.side_effect = [mock_registration(), mock_response]

    reporter = AqiMonReporter(
        url="http://test.com", device_name="TEST", session=mock_session
    )

    reporter.report_error(error=Exception("Ruh roh"))

    mock_session.post.assert_called_with(
        "http://test.com/api/error",
        json={
            "device_id": 3,
            "error_message": "Ruh roh",
        },
    )


def test_report_error_fails():
    mock_session = MagicMock(spec=requests.Session)

    mock_response = MagicMock(spec=Response)
    mock_response.raise_for_status.side_effect = RequestException("Failed response")

    mock_session.post.side_effect = [mock_registration(), mock_response]

    reporter = AqiMonReporter(
        url="http://test.com", device_name="TEST", session=mock_session
    )

    reporter.report_error(error=Exception("Ruh roh"))

    mock_session.post.assert_called_with(
        "http://test.com/api/error",
        json={
            "device_id": 3,
            "error_message": "Ruh roh",
        },
    )
