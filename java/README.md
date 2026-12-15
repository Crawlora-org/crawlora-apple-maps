# Crawlora Apple Maps API client for Java

The official Java client for Crawlora's hosted Apple Maps API. It exposes 19 endpoints covering place search and lookup, geocoding, directions, transit, and curated guides. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-apple-maps</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-java-console) to get an API key.

```java
import net.crawlora.apple-maps.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("query", "coffee"), Map.entry("latitude", 47.6062), Map.entry("longitude", -122.3321), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Apple Maps API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-apple-maps/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-apple-maps)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=apple-maps-java-api-docs)
