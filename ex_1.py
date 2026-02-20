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

# uv run ex_1.py