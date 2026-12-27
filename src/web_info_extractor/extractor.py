import requests

from .parser import parse_html


class ExtractionError(RuntimeError):
    """Raised when a web page cannot be fetched or processed."""


class WebInfoExtractor:
    def __init__(self, timeout: float = 10.0) -> None:
        self.timeout = timeout

    def _fetch(self, url: str) -> tuple[str, str]:
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            return response.text, getattr(response, "url", url) or url
        except requests.RequestException as exc:
            raise ExtractionError(f"Failed to fetch {url}: {exc}") from exc

    def fetch_html(self, url: str) -> str:
        html, _ = self._fetch(url)
        return html

    def extract(self, url: str) -> tuple[str, list[str]]:
        html, response_url = self._fetch(url)
        return parse_html(html, response_url)
