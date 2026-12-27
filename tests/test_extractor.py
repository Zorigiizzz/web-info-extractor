import requests

from web_info_extractor.extractor import ExtractionError, WebInfoExtractor


class FakeResponse:
    def __init__(
        self,
        text: str = "<title>Example</title>",
        url: str = "https://example.com/page",
    ) -> None:
        self.text = text
        self.url = url

    def raise_for_status(self) -> None:
        return None


def test_fetch_html_sets_timeout(monkeypatch) -> None:
    captured: dict[str, object] = {}

    def fake_get(url: str, timeout: float):
        captured["url"] = url
        captured["timeout"] = timeout
        return FakeResponse(text="<html>Example</html>")

    monkeypatch.setattr(requests, "get", fake_get)

    html = WebInfoExtractor(timeout=3.5).fetch_html("https://example.com")

    assert html == "<html>Example</html>"
    assert captured == {"url": "https://example.com", "timeout": 3.5}


def test_extract_returns_title_and_links(monkeypatch) -> None:
    def fake_get(url: str, timeout: float):
        return FakeResponse(
            text='<html><title>Example</title><a href="/about">About</a></html>',
            url="https://example.com/start",
        )

    monkeypatch.setattr(requests, "get", fake_get)

    title, links = WebInfoExtractor().extract("https://example.com")

    assert title == "Example"
    assert links == ["https://example.com/about"]


def test_request_timeout_is_handled(monkeypatch) -> None:
    def fake_get(url: str, timeout: float):
        raise requests.Timeout("timed out")

    monkeypatch.setattr(requests, "get", fake_get)

    try:
        WebInfoExtractor(timeout=1).extract("https://example.com")
    except ExtractionError as exc:
        assert "timed out" in str(exc)
    else:
        raise AssertionError("ExtractionError was not raised")


def test_http_error_is_handled(monkeypatch) -> None:
    class ErrorResponse(FakeResponse):
        def raise_for_status(self) -> None:
            raise requests.HTTPError("404 page not found")

    monkeypatch.setattr(requests, "get", lambda url, timeout: ErrorResponse())

    try:
        WebInfoExtractor().extract("https://example.com/missing")
    except ExtractionError as exc:
        assert "404 page not found" in str(exc)
    else:
        raise AssertionError("ExtractionError was not raised")
