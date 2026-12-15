# Apple Maps API endpoint reference and client usage

This reference lists all 19 public Apple Maps API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/apple-maps`, `crawlora-apple-maps`, and `crawlora-apple-maps` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Apple Maps locally; Crawlora is independent from and not endorsed by Apple Maps or its owners.

The package tracks the public API contract revision `sha256:b09330d63a20a02a60996fc3c6e808c73056cd4d6ece48529ffca4103b3cbb72` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `apple-maps`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `autocomplete` | `autocomplete` | `apple_maps.autocomplete` | `GET /apple-maps/autocomplete` | `query` (query, required), `latitude` (query, required), `longitude` (query, required), `span` (query, optional), `lang` (query, optional), `country` (query, optional) | Get Apple Maps search suggestions for a partial query |
| `categories` | `categories` | `apple_maps.categories` | `GET /apple-maps/categories` | `latitude` (query, required), `longitude` (query, required), `span` (query, optional), `lang` (query, optional), `country` (query, optional) | List Apple Maps browse categories for an area |
| `categorySearch` | `category_search` | `apple_maps.category_search` | `GET /apple-maps/category-search` | `category` (query, required), `latitude` (query, required), `longitude` (query, required), `span` (query, optional), `limit` (query, optional), `lang` (query, optional), `country` (query, optional), `filters` (query, optional), `sort` (query, optional; values: `best_match`, `distance`, `ratings`) | Browse one Apple Maps category near a coordinate |
| `directions` | `directions` | `apple_maps.directions` | `GET /apple-maps/directions` | `origin_latitude` (query, required), `origin_longitude` (query, required), `destination_latitude` (query, required), `destination_longitude` (query, required), `via` (query, optional), `mode` (query, optional; values: `driving`, `walking`, `cycling`), `avoid_tolls` (query, optional), `avoid_highways` (query, optional), `avoid_stairs` (query, optional), `depart_at` (query, optional), `detail` (query, optional; values: `summary`, `steps`, `full`), `lang` (query, optional), `country` (query, optional) | Get Apple Maps driving, walking, or cycling directions |
| `eta` | `eta` | `apple_maps.eta` | `GET /apple-maps/eta` | `origin_latitude` (query, required), `origin_longitude` (query, required), `destination_latitude` (query, required), `destination_longitude` (query, required), `mode` (query, optional; values: `driving`, `walking`), `country` (query, optional) | Get Apple Maps travel-time estimates between two points |
| `guide` | `guide` | `apple_maps.guide` | `GET /apple-maps/guides/guide` | `guide_id` (query, required), `lang` (query, optional), `country` (query, optional) | Get one Apple Guide with its places |
| `guides` | `guides` | `apple_maps.guides` | `GET /apple-maps/guides` | `city_id` (query, optional), `lang` (query, optional), `country` (query, optional) | Browse the Apple Guides home page worldwide or for one city |
| `guidesCities` | `guides_cities` | `apple_maps.guides_cities` | `GET /apple-maps/guides/cities` | `lang` (query, optional), `country` (query, optional) | List the regions and cities Apple Guides cover |
| `guidesLookup` | `guides_lookup` | `apple_maps.guides_lookup` | `GET /apple-maps/guides/lookup` | `guide_ids` (query, required), `lang` (query, optional), `country` (query, optional) | Resolve up to 20 Apple Guide ids to guide summaries |
| `guidesNearby` | `guides_nearby` | `apple_maps.guides_nearby` | `GET /apple-maps/guides/nearby` | `latitude` (query, required), `longitude` (query, required), `span` (query, optional), `lang` (query, optional), `country` (query, optional) | Get the Apple Guides curated for the area around a coordinate |
| `guidesPublisher` | `guides_publisher` | `apple_maps.guides_publisher` | `GET /apple-maps/guides/publisher` | `publisher_id` (query, required), `city_id` (query, optional), `lang` (query, optional), `country` (query, optional) | Get one Apple Guides publisher and its guides |
| `guidesPublishers` | `guides_publishers` | `apple_maps.guides_publishers` | `GET /apple-maps/guides/publishers` | `city_id` (query, optional), `lang` (query, optional), `country` (query, optional) | List Apple Guides publishers worldwide or for one city |
| `place` | `place` | `apple_maps.place` | `GET /apple-maps/place` | `place_id` (query, required), `lang` (query, optional), `country` (query, optional) | Get one Apple Maps place's full detail |
| `placePhotos` | `place_photos` | `apple_maps.place_photos` | `GET /apple-maps/place/photos` | `place_id` (query, required), `lang` (query, optional), `country` (query, optional) | List every photo Apple Maps carries for a place |
| `places` | `places` | `apple_maps.places` | `GET /apple-maps/places` | `place_ids` (query, required), `lang` (query, optional), `country` (query, optional) | Get full detail for up to 20 Apple Maps places in one call |
| `reverseGeocode` | `reverse_geocode` | `apple_maps.reverse_geocode` | `GET /apple-maps/reverse-geocode` | `latitude` (query, required), `longitude` (query, required), `lang` (query, optional), `country` (query, optional) | Reverse-geocode a coordinate with Apple Maps |
| `search` | `search` | `apple_maps.search` | `GET /apple-maps/search` | `query` (query, required), `latitude` (query, required), `longitude` (query, required), `span` (query, optional), `limit` (query, optional), `lang` (query, optional), `country` (query, optional), `filters` (query, optional), `sort` (query, optional; values: `best_match`, `distance`, `ratings`) | Search Apple Maps places near a coordinate |
| `transitDepartures` | `transit_departures` | `apple_maps.transit_departures` | `GET /apple-maps/transit-departures` | `place_id` (query, required), `lang` (query, optional), `country` (query, optional) | Get a transit stop's lines and live departures from Apple Maps |
| `venueBrowse` | `venue_browse` | `apple_maps.venue_browse` | `GET /apple-maps/venue/browse` | `place_id` (query, required), `category` (query, optional), `limit` (query, optional), `lang` (query, optional), `country` (query, optional) | Browse the stores and places inside a venue on Apple Maps |

## Client forms

- JavaScript: import `AppleMapsClient` (also exported as `Client`) from `@crawlora-org/apple-maps`; use `new AppleMapsClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `AppleMapsClient` (also exported as `Client`) from `crawlora_apple_maps`; use `with AppleMapsClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncAppleMapsClient`, used with `async with` and `await`.
- Rust: add `crawlora-apple-maps` with Cargo; import `Client` and the generated operation parameter struct, then call `client.apple-maps.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-apple-maps/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
