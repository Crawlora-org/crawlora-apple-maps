import os

from crawlora_apple_maps import AppleMapsClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with AppleMapsClient(api_key=api_key) as client:
    search = client.search(query='coffee', latitude=47.6062, longitude=-122.3321, limit=3)
    print('search', search)
    reverse_geocode = client.reverse_geocode(latitude=47.6062, longitude=-122.3321)
    print('reverse_geocode', reverse_geocode)
