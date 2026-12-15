# Crawlora Apple Maps API client for PHP (`crawlora/apple-maps`)

This PHP package calls Crawlora's hosted Apple Maps API at `https://api.crawlora.net/api/v1`. It exposes 19 endpoints covering place search and lookup, geocoding, directions, transit, and curated guides. It does not call or scrape Apple Maps directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-php-pricing)

## Install

```sh
composer require crawlora/apple-maps
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\AppleMaps\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("apple-maps-search", ['query' => 'coffee', 'latitude' => 47.6062, 'longitude' => -122.3321, 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 19 API operations.

## Supported Apple Maps API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-apple-maps/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-apple-maps). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-apple-maps/blob/main/docs/usage.md).
