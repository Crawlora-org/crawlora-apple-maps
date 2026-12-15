<?php

declare(strict_types=1);

namespace Crawlora\AppleMaps;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'apple-maps';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 19;
    public const OPERATION_IDS = ["apple-maps-autocomplete", "apple-maps-categories", "apple-maps-category-search", "apple-maps-directions", "apple-maps-eta", "apple-maps-guide", "apple-maps-guides", "apple-maps-guides-cities", "apple-maps-guides-lookup", "apple-maps-guides-nearby", "apple-maps-guides-publisher", "apple-maps-guides-publishers", "apple-maps-place", "apple-maps-place-photos", "apple-maps-places", "apple-maps-reverse-geocode", "apple-maps-search", "apple-maps-transit-departures", "apple-maps-venue-browse"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"apple-maps-autocomplete": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-autocomplete", "method": "GET", "params": [{"description": "Partial search text to complete", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "blue bot"}, {"description": "Center latitude the suggestions are biased to", "in": "query", "name": "latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Center longitude the suggestions are biased to", "in": "query", "name": "longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Viewport size in degrees around the center. Defaults to 0.05; minimum 0.001, maximum 5.", "in": "query", "name": "span", "type": "number", "x-example": 0.05}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/autocomplete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}, {"in": "query", "name": "span", "type": "number"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-categories": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-categories", "method": "GET", "params": [{"description": "Center latitude", "in": "query", "name": "latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Center longitude", "in": "query", "name": "longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Viewport size in degrees around the center. Defaults to 0.05; minimum 0.001, maximum 5.", "in": "query", "name": "span", "type": "number", "x-example": 0.05}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}, {"in": "query", "name": "span", "type": "number"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-category-search": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-category-search", "method": "GET", "params": [{"description": "Category name (e.g. Coffee Shops, Restaurants) or key from /apple-maps/categories for the same area", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "Coffee Shops"}, {"description": "Search center latitude", "in": "query", "name": "latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Search center longitude", "in": "query", "name": "longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Search viewport size in degrees around the center. Defaults to 0.05; minimum 0.001, maximum 5.", "in": "query", "name": "span", "type": "number", "x-example": 0.05}, {"description": "Max places returned. Defaults to 25, maximum 100.", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Comma-separated filter keys from the filters block of an unfiltered category search for the same category and area. Unknown keys return 400 listing the available keys. Costs a second upstream call.", "in": "query", "name": "filters", "type": "string", "x-example": "OPEN_NOW"}, {"description": "Result order. Costs a second upstream call.", "enum": ["best_match", "distance", "ratings"], "in": "query", "name": "sort", "type": "string", "x-example": "ratings"}], "path": "/apple-maps/category-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}, {"in": "query", "name": "span", "type": "number"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "filters", "type": "string"}, {"enum": ["best_match", "distance", "ratings"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-directions": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-directions", "method": "GET", "params": [{"description": "Origin latitude", "in": "query", "name": "origin_latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Origin longitude", "in": "query", "name": "origin_longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Destination latitude", "in": "query", "name": "destination_latitude", "required": true, "type": "number", "x-example": 37.8199}, {"description": "Destination longitude", "in": "query", "name": "destination_longitude", "required": true, "type": "number", "x-example": -122.4783}, {"description": "Intermediate stops as lat,lng pairs separated by |, at most 8", "in": "query", "name": "via", "type": "string", "x-example": "37.7955,-122.3937"}, {"description": "Travel mode. Defaults to driving.", "enum": ["driving", "walking", "cycling"], "in": "query", "name": "mode", "type": "string", "x-example": "driving"}, {"description": "Driving only: prefer routes without tolls", "in": "query", "name": "avoid_tolls", "type": "boolean", "x-example": false}, {"description": "Driving only: prefer routes without highways", "in": "query", "name": "avoid_highways", "type": "boolean", "x-example": false}, {"description": "Walking only: prefer routes without stairs", "in": "query", "name": "avoid_stairs", "type": "boolean", "x-example": false}, {"description": "Departure time as RFC 3339 for traffic-aware estimates. Defaults to now.", "in": "query", "name": "depart_at", "type": "string", "x-example": "2026-09-07T08:30:00Z"}, {"description": "How much of each route to return. Defaults to steps.", "enum": ["summary", "steps", "full"], "in": "query", "name": "detail", "type": "string", "x-example": "steps"}, {"description": "Language for road names and instructions as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/directions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin_latitude", "required": true, "type": "number"}, {"in": "query", "name": "origin_longitude", "required": true, "type": "number"}, {"in": "query", "name": "destination_latitude", "required": true, "type": "number"}, {"in": "query", "name": "destination_longitude", "required": true, "type": "number"}, {"in": "query", "name": "via", "type": "string"}, {"enum": ["driving", "walking", "cycling"], "in": "query", "name": "mode", "type": "string"}, {"in": "query", "name": "avoid_tolls", "type": "boolean"}, {"in": "query", "name": "avoid_highways", "type": "boolean"}, {"in": "query", "name": "avoid_stairs", "type": "boolean"}, {"in": "query", "name": "depart_at", "type": "string"}, {"enum": ["summary", "steps", "full"], "in": "query", "name": "detail", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-eta": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-eta", "method": "GET", "params": [{"description": "Origin latitude", "in": "query", "name": "origin_latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Origin longitude", "in": "query", "name": "origin_longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Destination latitude", "in": "query", "name": "destination_latitude", "required": true, "type": "number", "x-example": 37.8199}, {"description": "Destination longitude", "in": "query", "name": "destination_longitude", "required": true, "type": "number", "x-example": -122.4783}, {"description": "Travel mode. Defaults to driving.", "enum": ["driving", "walking"], "in": "query", "name": "mode", "type": "string", "x-example": "driving"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/eta", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin_latitude", "required": true, "type": "number"}, {"in": "query", "name": "origin_longitude", "required": true, "type": "number"}, {"in": "query", "name": "destination_latitude", "required": true, "type": "number"}, {"in": "query", "name": "destination_longitude", "required": true, "type": "number"}, {"enum": ["driving", "walking"], "in": "query", "name": "mode", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guide": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guide", "method": "GET", "params": [{"description": "Guide id: from the guides home, a publisher page, a place's guide_ids, or the curated= value in a maps.apple.com/guides URL", "in": "query", "name": "guide_id", "required": true, "type": "string", "x-example": "13100041759208417726"}, {"description": "Display language as a BCP 47 tag, e.g. en-US, fr-FR. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides/guide", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "guide_id", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guides": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guides", "method": "GET", "params": [{"description": "City id from /apple-maps/guides/cities. Omit for the Worldwide guides home.", "in": "query", "name": "city_id", "type": "string", "x-example": "8077516530309122779"}, {"description": "Display language as a BCP 47 tag, e.g. en-US, fr-FR. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guides-cities": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guides-cities", "method": "GET", "params": [{"description": "Display language as a BCP 47 tag, e.g. en-US, fr-FR. Region and city names follow it. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides/cities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guides-lookup": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guides-lookup", "method": "GET", "params": [{"description": "Comma-separated Apple guide ids, 1 to 20", "in": "query", "name": "guide_ids", "required": true, "type": "string", "x-example": "13100041759208417726,17954826775154719886"}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "guide_ids", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guides-nearby": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guides-nearby", "method": "GET", "params": [{"description": "Latitude of the area", "in": "query", "name": "latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Longitude of the area", "in": "query", "name": "longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Viewport size in degrees around the center. Defaults to 0.05; minimum 0.001, maximum 5.", "in": "query", "name": "span", "type": "number", "x-example": 0.05}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides/nearby", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}, {"in": "query", "name": "span", "type": "number"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guides-publisher": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guides-publisher", "method": "GET", "params": [{"description": "Publisher id: from the guides home or publishers list, a guide's publisher.id, or the publisher= value in a maps.apple.com/guides URL", "in": "query", "name": "publisher_id", "required": true, "type": "string", "x-example": "1706564968711360917"}, {"description": "Restrict to one city: an id from this publisher's own cities list", "in": "query", "name": "city_id", "type": "string", "x-example": "18366846785603624515"}, {"description": "Display language as a BCP 47 tag, e.g. en-US, fr-FR. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides/publisher", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "publisher_id", "required": true, "type": "string"}, {"in": "query", "name": "city_id", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guides-publishers": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guides-publishers", "method": "GET", "params": [{"description": "City id from /apple-maps/guides/cities. Omit for the Worldwide publisher list.", "in": "query", "name": "city_id", "type": "string", "x-example": "8077516530309122779"}, {"description": "Display language as a BCP 47 tag, e.g. en-US, fr-FR. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides/publishers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-place": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-place", "method": "GET", "params": [{"description": "Apple place ID: external form (I594FECA0B369D14A) or numeric id from a search result", "in": "query", "name": "place_id", "required": true, "type": "string", "x-example": "I594FECA0B369D14A"}, {"description": "Display language as a BCP 47 tag, e.g. en-US, ja-JP, de-DE. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code selecting Apple's regional catalog. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/place", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place_id", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-place-photos": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-place-photos", "method": "GET", "params": [{"description": "Apple place ID (external I... form or numeric id)", "in": "query", "name": "place_id", "required": true, "type": "string", "x-example": "I594FECA0B369D14A"}, {"description": "Display language as a BCP 47 tag, e.g. en-US. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/place/photos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place_id", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-places": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-places", "method": "GET", "params": [{"description": "Comma-separated Apple place ids, 1 to 20", "in": "query", "name": "place_ids", "required": true, "type": "string", "x-example": "I594FECA0B369D14A,243355970509228267"}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/places", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place_ids", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-reverse-geocode": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-reverse-geocode", "method": "GET", "params": [{"description": "Latitude to reverse-geocode", "in": "query", "name": "latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Longitude to reverse-geocode", "in": "query", "name": "longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/reverse-geocode", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-search": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-search", "method": "GET", "params": [{"description": "Keyword, business name, category, or street address to search for", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "coffee"}, {"description": "Search center latitude", "in": "query", "name": "latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Search center longitude", "in": "query", "name": "longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Search viewport size in degrees of latitude/longitude around the center. Defaults to 0.05 (roughly a 5km box); minimum 0.001, maximum 5.", "in": "query", "name": "span", "type": "number", "x-example": 0.05}, {"description": "Max places returned. Defaults to 25, maximum 100.", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Display language as a BCP 47 tag, e.g. en-US, ja-JP, de-DE. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code selecting Apple's regional catalog. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Comma-separated filter keys from the filters block of an unfiltered search for the same query and area, e.g. OPEN_NOW, TOP_RATED, FEATURED_IN_GUIDES, PRICE_RANGE_MODERATE, modern_pizza_restaurant, ACCEPTS_CREDIT_CARDS. Unknown keys return 400 listing the available keys. Costs a second upstream search.", "in": "query", "name": "filters", "type": "string", "x-example": "OPEN_NOW,modern_pizza_restaurant"}, {"description": "Result order. Costs a second upstream search.", "enum": ["best_match", "distance", "ratings"], "in": "query", "name": "sort", "type": "string", "x-example": "ratings"}], "path": "/apple-maps/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}, {"in": "query", "name": "span", "type": "number"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "filters", "type": "string"}, {"enum": ["best_match", "distance", "ratings"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-transit-departures": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-transit-departures", "method": "GET", "params": [{"description": "Apple place ID of a transit stop or station (external I... form or numeric id)", "in": "query", "name": "place_id", "required": true, "type": "string", "x-example": "5261664738367631956"}, {"description": "Display language as a BCP 47 tag, e.g. en-US. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/transit-departures", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place_id", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-venue-browse": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-venue-browse", "method": "GET", "params": [{"description": "Apple place ID of the venue (external I... form or numeric id)", "in": "query", "name": "place_id", "required": true, "type": "string", "x-example": "14643260860569849804"}, {"description": "Directory category or subcategory to browse, by name (case-insensitive) or key from the venue's directory. Omit to list the directory only.", "in": "query", "name": "category", "type": "string", "x-example": "Clothes"}, {"description": "Max places returned. Defaults to 25, maximum 100.", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Display language as a BCP 47 tag, e.g. en-US. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/venue/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place_id", "required": true, "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-apple-maps-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function autocomplete(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-autocomplete", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-categories", $params, $responseType);
    }
    public function category_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-category-search", $params, $responseType);
    }
    public function directions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-directions", $params, $responseType);
    }
    public function eta(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-eta", $params, $responseType);
    }
    public function guides(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-guides", $params, $responseType);
    }
    public function guides_cities(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-guides-cities", $params, $responseType);
    }
    public function guide(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-guide", $params, $responseType);
    }
    public function guides_lookup(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-guides-lookup", $params, $responseType);
    }
    public function guides_nearby(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-guides-nearby", $params, $responseType);
    }
    public function guides_publisher(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-guides-publisher", $params, $responseType);
    }
    public function guides_publishers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-guides-publishers", $params, $responseType);
    }
    public function place(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-place", $params, $responseType);
    }
    public function place_photos(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-place-photos", $params, $responseType);
    }
    public function places(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-places", $params, $responseType);
    }
    public function reverse_geocode(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-reverse-geocode", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-search", $params, $responseType);
    }
    public function transit_departures(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-transit-departures", $params, $responseType);
    }
    public function venue_browse(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("apple-maps-venue-browse", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
