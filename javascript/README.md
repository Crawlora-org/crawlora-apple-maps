# @crawlora-org/apple-maps — Apple Maps API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Apple Maps API.
It exposes 19 API endpoints for place search and lookup, geocoding, directions, transit, and curated guides through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-javascript-homepage). It does not run a browser or scrape Apple Maps locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Apple Maps or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-javascript-pricing)

## Install

```sh
npm install @crawlora-org/apple-maps
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { AppleMapsClient } from "@crawlora-org/apple-maps";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new AppleMapsClient({ apiKey });
const result1 = await client.search({ query: "coffee", latitude: 47.6062, longitude: -122.3321, limit: 3 });
console.log(result1);
const result2 = await client.reverseGeocode({ latitude: 47.6062, longitude: -122.3321 });
console.log(result2);
```

The client also exports `Client` as an alias for `AppleMapsClient`. Operation
methods are available directly in camelCase and through the `apple-maps`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-apple-maps/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-apple-maps/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Apple Maps API endpoints

This package exposes each route below as a direct method and through the `apple-maps` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-apple-maps/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
