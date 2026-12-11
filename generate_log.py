from lib import generate_log as _implementation
from lib.generate_log import build_parser, fetch_data, generate_log, main

requests = _implementation.requests


if __name__ == "__main__":
    raise SystemExit(main())
