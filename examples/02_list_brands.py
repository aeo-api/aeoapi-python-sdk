"""Read brands across pages."""

import os

from aeo_sdk import AeoClient, iter_items

with AeoClient(os.environ["AEO_API_KEY"], base_url="https://api.aeoapi.dev") as client:
    for brand in iter_items(client.v2_get_brands, limit=10):
        print(brand)
