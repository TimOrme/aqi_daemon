from requests import HTTPError, RequestException, Session

from aqi_daemon.reporter import ReadReport, ReaderStatus

import logging

LOG = logging.getLogger(__name__)


class AqiMonReporter:
    def __init__(self, url: str, device_name: str, session: Session):
        self.url: str = url
        self.session = session
        self.device_id: int = self._register_device(device_name)

    def _register_device(self, device_name: str) -> int:
        response = self.session.post(
            self.url + "/api/register", json={"device_name": device_name}
        )

        response.raise_for_status()

        device_id = response.json()["device_id"]
        self.device_id = device_id
        return device_id

    def report_read(self, read: ReadReport):
        try:
            response = self.session.post(
                self.url + "/api/read",
                json={
                    "device_id": self.device_id,
                    "pmten": read.pmten,
                    "pmtwofive": read.pmtwofive,
                    "carbon_monoxide": read.carbon_monoxide,
                    "ground_level_ozone": read.ground_level_ozone,
                    "nitrogen_dioxide": read.nitrogen_dioxide,
                    "sulfur_dioxide": read.sulfur_dioxide,
                },
            )

            response.raise_for_status()
        except RequestException as e:
            LOG.error("Failed to report read: %s", e)

    def report_status(self, status: ReaderStatus):
        try:
            response = self.session.post(
                self.url + "/api/status",
                json={"device_id": self.device_id, "status": status.name},
            )
            response.raise_for_status()
        except RequestException as e:
            LOG.error("Failed to report device status: %s", e)

    def report_error(self, error: Exception):
        try:
            response = self.session.post(
                self.url + "/api/error",
                json={"device_id": self.device_id, "error_message": str(error)},
            )
            response.raise_for_status()
        except RequestException as e:
            LOG.error("Failed to report error status: %s", e)
