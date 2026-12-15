# Apple Maps clients for Crawlora

Official Crawlora client packages for the hosted Apple Maps API. Access 19 API endpoints covering place search and lookup, geocoding, directions, transit, and curated guides from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Apple Maps locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Apple Maps or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/apple-maps`](javascript/README.md)
- Python: [`crawlora-apple-maps`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-apple-maps`](go.mod)
- Ruby: [`crawlora-apple-maps`](ruby/README.md)
- Java: [`net.crawlora:crawlora-apple-maps:0.1.0`](java/README.md)
- PHP: [`crawlora/apple-maps`](php/README.md)
- Rust: [`crawlora-apple-maps`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 19 selected public Apple Maps API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/apple-maps/autocomplete` | `apple-maps-autocomplete` | Get Apple Maps search suggestions for a partial query |
| `GET` | `/apple-maps/categories` | `apple-maps-categories` | List Apple Maps browse categories for an area |
| `GET` | `/apple-maps/category-search` | `apple-maps-category-search` | Browse one Apple Maps category near a coordinate |
| `GET` | `/apple-maps/directions` | `apple-maps-directions` | Get Apple Maps driving, walking, or cycling directions |
| `GET` | `/apple-maps/eta` | `apple-maps-eta` | Get Apple Maps travel-time estimates between two points |
| `GET` | `/apple-maps/guides` | `apple-maps-guides` | Browse the Apple Guides home page worldwide or for one city |
| `GET` | `/apple-maps/guides/cities` | `apple-maps-guides-cities` | List the regions and cities Apple Guides cover |
| `GET` | `/apple-maps/guides/guide` | `apple-maps-guide` | Get one Apple Guide with its places |
| `GET` | `/apple-maps/guides/lookup` | `apple-maps-guides-lookup` | Resolve up to 20 Apple Guide ids to guide summaries |
| `GET` | `/apple-maps/guides/nearby` | `apple-maps-guides-nearby` | Get the Apple Guides curated for the area around a coordinate |
| `GET` | `/apple-maps/guides/publisher` | `apple-maps-guides-publisher` | Get one Apple Guides publisher and its guides |
| `GET` | `/apple-maps/guides/publishers` | `apple-maps-guides-publishers` | List Apple Guides publishers worldwide or for one city |
| `GET` | `/apple-maps/place` | `apple-maps-place` | Get one Apple Maps place's full detail |
| `GET` | `/apple-maps/place/photos` | `apple-maps-place-photos` | List every photo Apple Maps carries for a place |
| `GET` | `/apple-maps/places` | `apple-maps-places` | Get full detail for up to 20 Apple Maps places in one call |
| `GET` | `/apple-maps/reverse-geocode` | `apple-maps-reverse-geocode` | Reverse-geocode a coordinate with Apple Maps |
| `GET` | `/apple-maps/search` | `apple-maps-search` | Search Apple Maps places near a coordinate |
| `GET` | `/apple-maps/transit-departures` | `apple-maps-transit-departures` | Get a transit stop's lines and live departures from Apple Maps |
| `GET` | `/apple-maps/venue/browse` | `apple-maps-venue-browse` | Browse the stores and places inside a venue on Apple Maps |

## License

MIT. See [LICENSE](LICENSE).
