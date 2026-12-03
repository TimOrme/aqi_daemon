from _pytest.monkeypatch import MonkeyPatch

from aqi_daemon.config import get_config_from_env, Config


def test_get_config_from_env(monkeypatch: MonkeyPatch):

    monkeypatch.setenv("AQIMON_POLL_FREQUENCY_SEC", "1")
    monkeypatch.setenv("AQIMON_READER_TYPE", "reader")
    monkeypatch.setenv("AQIMON_USB_PATH", "path")
    monkeypatch.setenv("AQIMON_SLEEP_SEC_BETWEEN_READS", "2")
    monkeypatch.setenv("AQIMON_WARM_UP_SEC", "4")
    monkeypatch.setenv("AQIMON_COMMAND_WAIT_TIME", "5")
    monkeypatch.setenv("AQIMON_SAMPLE_COUNT_PER_READ", "3")
    monkeypatch.setenv("AQIMON_EPA_LOOKBACK_MIN", "6")
    monkeypatch.setenv("AQID_REPORTER_TYPE", "reporter")
    monkeypatch.setenv("AQID_AQIMON_URL", "aqimon_url")
    config = get_config_from_env()

    assert config == Config(
        poll_frequency_sec = 1,

    reader_type= "reader"
,
    # Nova PM properties
    usb_path = "path",
    sleep_sec_between_reads = 2,
    sample_count_per_read = 3,
    warm_up_sec = 4,
    command_wait_time = 5,

    # EPA Properties
    epa_lookback_minutes = 6,

    # Reporter properties
    reporter_type = "reporter",

    aqimon_url = "aqimon_url"
    )



def test_get_config_from_env_defaults():

    config = get_config_from_env()

    assert config == Config(
        poll_frequency_sec=900, reader_type='NOVAPM', usb_path='/dev/ttyUSB0', sleep_sec_between_reads=5, sample_count_per_read=5, warm_up_sec=15, command_wait_time=1, epa_lookback_minutes=480, reporter_type='aqimon', aqimon_url=None
    )