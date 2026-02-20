#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "requests",
#   "rich",
# ]
# ///
import requests
from rich.pretty import pprint

resp = requests.get("https://httpbin.org/get")
pprint(resp.json())

# ./ex_2.py