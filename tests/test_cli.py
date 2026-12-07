import logging

import pytest
from requests import ConnectionError, Response

from lab8.cli import main


def test_console_result(capsys):
    assert main(["calc", "add", "0.1", "0.2"]) == 0
    assert capsys.readouterr().out == "0.3\n"


def test_calculation_error_is_logged(caplog, capsys):
    assert main(["calc", "divide", "1", "0"]) == 1
    assert capsys.readouterr().out == ""
    assert "Деление на ноль" in caplog.text


def test_success_is_logged(caplog):
    caplog.set_level(logging.INFO, logger="lab8.cli")
    assert main(["--verbose", "calc", "multiply", "-3", "4"]) == 0
    assert "Операция multiply выполнена" in caplog.text


@pytest.mark.parametrize(
    ("body", "status", "exit_code", "output"),
    [
        (b'{"operation":"add","left":0.1,"right":0.2}', 200, 0, "0.3\n"),
        (b'{"operation":"divide","left":"1","right":"4"}', 200, 0, "0.25\n"),
        (b'{"operation":"add","left":true,"right":2}', 200, 1, ""),
        (b"no JSON", 200, 1, ""),
        (b"{}", 404, 1, ""),
    ],
)
def test_fetch(monkeypatch, capsys, body, status, exit_code, output):
    url = "http://127.0.0.1:8765/expression.json"

    def get(requested_url, *, timeout):
        assert requested_url == url
        assert timeout == 5
        response = Response()
        response.status_code = status
        response._content = body
        return response

    monkeypatch.setattr("lab8.http_input.requests.get", get)
    assert main(["fetch", url]) == exit_code
    assert capsys.readouterr().out == output


def test_network_error_is_logged(monkeypatch, caplog):
    def get(*args, **kwargs):
        raise ConnectionError

    monkeypatch.setattr("lab8.http_input.requests.get", get)
    assert main(["fetch", "http://127.0.0.1:8765/expression.json"]) == 1
    assert "Не удалось загрузить выражение по HTTP" in caplog.text
