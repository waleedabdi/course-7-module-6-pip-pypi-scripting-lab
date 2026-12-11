import argparse
from datetime import datetime

import requests


def generate_log(data):
    """Write a list of log entries to today's dated log file."""
    if not isinstance(data, list):
        raise ValueError("Log data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data(url="https://jsonplaceholder.typicode.com/posts/1"):
    """Fetch a JSON object from a URL using requests."""
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
    except (requests.RequestException, ValueError):
        return {}
    return {}


def build_parser():
    parser = argparse.ArgumentParser(description="Fetch data and write it to a dated log file")
    parser.add_argument(
        "--url",
        default="https://jsonplaceholder.typicode.com/posts/1",
        help="JSON endpoint to fetch",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    data = fetch_data(args.url)
    title = data.get("title", "No title found")
    print("Fetched Post Title:", title)
    generate_log([title])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
