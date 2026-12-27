import sys

import requests

import web_info_extractor


class FakeResponse:
    text = '<html><title>Example</title><a href="/about">About</a></html>'
    url = "https://example.com/page"

    def raise_for_status(self) -> None:
        return None


def test_main_success(monkeypatch, capsys) -> None:
    monkeypatch.setattr(sys, "argv", ["web-info-extractor", "https://example.com"])
    monkeypatch.setattr(requests, "get", lambda url, timeout: FakeResponse())

    web_info_extractor.main()

    output = capsys.readouterr().out
    assert "标题: Example" in output
    assert "链接数量: 1" in output
    assert "https://example.com/about" in output


def test_main_failure(monkeypatch, capsys) -> None:
    monkeypatch.setattr(sys, "argv", ["web-info-extractor", "https://example.com"])

    def fake_get(url: str, timeout: float):
        raise requests.ConnectionError("connection failed")

    monkeypatch.setattr(requests, "get", fake_get)

    web_info_extractor.main()

    output = capsys.readouterr().out
    assert "错误：" in output
    assert "connection failed" in output


def test_main_accepts_url_from_interactive_input(monkeypatch, capsys) -> None:
    monkeypatch.setattr(sys, "argv", ["web-info-extractor"])
    monkeypatch.setattr("builtins.input", lambda prompt: "https://example.com")
    monkeypatch.setattr(requests, "get", lambda url, timeout: FakeResponse())

    web_info_extractor.main()

    output = capsys.readouterr().out
    assert "标题: Example" in output
    assert "https://example.com/about" in output


def test_main_rejects_empty_interactive_url(monkeypatch, capsys) -> None:
    monkeypatch.setattr(sys, "argv", ["web-info-extractor"])
    monkeypatch.setattr("builtins.input", lambda prompt: "")

    web_info_extractor.main()

    assert "URL 不能为空" in capsys.readouterr().out
