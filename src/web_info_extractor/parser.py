from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup


def parse_html(html: str, base_url: str) -> tuple[str, list[str]]:
    """Parse a page title and its unique absolute HTTP(S) links."""
    soup = BeautifulSoup(html, "html.parser")
    title_tag = soup.find("title")
    title = " ".join(title_tag.stripped_strings) if title_tag else ""

    links: list[str] = []
    seen: set[str] = set()
    for anchor in soup.find_all("a", href=True):
        href = str(anchor["href"]).strip()
        if not href or href.startswith("#"):
            continue

        try:
            absolute = urljoin(base_url, href)
            parsed = urlsplit(absolute)
        except ValueError:
            continue
        if parsed.scheme.lower() not in {"http", "https"}:
            continue
        if not parsed.netloc:
            continue
        if absolute not in seen:
            seen.add(absolute)
            links.append(absolute)

    return title, links
