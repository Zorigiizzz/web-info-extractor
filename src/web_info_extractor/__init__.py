import argparse

from .extractor import ExtractionError, WebInfoExtractor


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract title and links from a webpage"
    )
    parser.add_argument("url", nargs="?", help="Webpage URL")
    args = parser.parse_args()

    url = args.url or input("请输入 URL: ").strip()
    if not url:
        print("错误：URL 不能为空")
        return

    try:
        title, links = WebInfoExtractor().extract(url)
    except ExtractionError as exc:
        print(f"错误：{exc}")
        return

    print(f"标题: {title}")
    print(f"链接数量: {len(links)}")
    print("链接列表:")
    for link in links:
        print(link)


__all__ = ["WebInfoExtractor", "main"]
