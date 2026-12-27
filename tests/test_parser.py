from web_info_extractor.parser import parse_html


def test_extract_title_and_links() -> None:
    html = """
    <html>
      <head><title>  Example  Page  </title></head>
      <body>
        <a href="/about">About</a>
        <a href="https://example.org/contact">Contact</a>
      </body>
    </html>
    """

    title, links = parse_html(html, "https://example.com/page")

    assert title == "Example  Page"
    assert links == ["https://example.com/about", "https://example.org/contact"]


def test_extract_without_title() -> None:
    title, links = parse_html(
        '<a href="https://example.com">Link</a>', "https://example.com"
    )

    assert title == ""
    assert links == ["https://example.com"]


def test_duplicate_links_are_deduplicated() -> None:
    html = """
    <a href="/same">One</a>
    <a href="https://example.com/same">Two</a>
    <a href="/same">Three</a>
    """

    _, links = parse_html(html, "https://example.com/page")

    assert links == ["https://example.com/same"]


def test_invalid_links_are_skipped() -> None:
    html = """
    <a href="">Empty</a>
    <a href="   ">Whitespace</a>
    <a href="#section">Anchor</a>
    <a href="mailto:user@example.com">Mail</a>
    <a href="javascript:void(0)">JavaScript</a>
    <a href="http://[bad">Malformed</a>
    <a href="http:///missing-host">Missing host</a>
    """

    _, links = parse_html(html, "https://example.com/page")

    assert links == []
