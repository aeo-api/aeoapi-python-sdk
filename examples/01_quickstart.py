"""Read the account overview."""

import os

from aeo_sdk import AeoClient

with AeoClient(os.environ["AEO_API_KEY"], base_url="https://api.aeoapi.dev") as client:
    account = client.v2_get_account()
    print(account.data)
