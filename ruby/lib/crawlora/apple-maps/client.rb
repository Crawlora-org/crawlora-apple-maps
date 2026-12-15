require "json"
require "net/http"
require "uri"

module Crawlora
  module AppleMaps
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"apple-maps-autocomplete": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-autocomplete", "method": "GET", "params": [{"description": "Partial search text to complete", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "blue bot"}, {"description": "Center latitude the suggestions are biased to", "in": "query", "name": "latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Center longitude the suggestions are biased to", "in": "query", "name": "longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Viewport size in degrees around the center. Defaults to 0.05; minimum 0.001, maximum 5.", "in": "query", "name": "span", "type": "number", "x-example": 0.05}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/autocomplete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}, {"in": "query", "name": "span", "type": "number"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-categories": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-categories", "method": "GET", "params": [{"description": "Center latitude", "in": "query", "name": "latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Center longitude", "in": "query", "name": "longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Viewport size in degrees around the center. Defaults to 0.05; minimum 0.001, maximum 5.", "in": "query", "name": "span", "type": "number", "x-example": 0.05}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}, {"in": "query", "name": "span", "type": "number"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-category-search": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-category-search", "method": "GET", "params": [{"description": "Category name (e.g. Coffee Shops, Restaurants) or key from /apple-maps/categories for the same area", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "Coffee Shops"}, {"description": "Search center latitude", "in": "query", "name": "latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Search center longitude", "in": "query", "name": "longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Search viewport size in degrees around the center. Defaults to 0.05; minimum 0.001, maximum 5.", "in": "query", "name": "span", "type": "number", "x-example": 0.05}, {"description": "Max places returned. Defaults to 25, maximum 100.", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Comma-separated filter keys from the filters block of an unfiltered category search for the same category and area. Unknown keys return 400 listing the available keys. Costs a second upstream call.", "in": "query", "name": "filters", "type": "string", "x-example": "OPEN_NOW"}, {"description": "Result order. Costs a second upstream call.", "enum": ["best_match", "distance", "ratings"], "in": "query", "name": "sort", "type": "string", "x-example": "ratings"}], "path": "/apple-maps/category-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}, {"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}, {"in": "query", "name": "span", "type": "number"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "filters", "type": "string"}, {"enum": ["best_match", "distance", "ratings"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-directions": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-directions", "method": "GET", "params": [{"description": "Origin latitude", "in": "query", "name": "origin_latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Origin longitude", "in": "query", "name": "origin_longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Destination latitude", "in": "query", "name": "destination_latitude", "required": true, "type": "number", "x-example": 37.8199}, {"description": "Destination longitude", "in": "query", "name": "destination_longitude", "required": true, "type": "number", "x-example": -122.4783}, {"description": "Intermediate stops as lat,lng pairs separated by |, at most 8", "in": "query", "name": "via", "type": "string", "x-example": "37.7955,-122.3937"}, {"description": "Travel mode. Defaults to driving.", "enum": ["driving", "walking", "cycling"], "in": "query", "name": "mode", "type": "string", "x-example": "driving"}, {"description": "Driving only: prefer routes without tolls", "in": "query", "name": "avoid_tolls", "type": "boolean", "x-example": false}, {"description": "Driving only: prefer routes without highways", "in": "query", "name": "avoid_highways", "type": "boolean", "x-example": false}, {"description": "Walking only: prefer routes without stairs", "in": "query", "name": "avoid_stairs", "type": "boolean", "x-example": false}, {"description": "Departure time as RFC 3339 for traffic-aware estimates. Defaults to now.", "in": "query", "name": "depart_at", "type": "string", "x-example": "2026-09-07T08:30:00Z"}, {"description": "How much of each route to return. Defaults to steps.", "enum": ["summary", "steps", "full"], "in": "query", "name": "detail", "type": "string", "x-example": "steps"}, {"description": "Language for road names and instructions as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/directions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin_latitude", "required": true, "type": "number"}, {"in": "query", "name": "origin_longitude", "required": true, "type": "number"}, {"in": "query", "name": "destination_latitude", "required": true, "type": "number"}, {"in": "query", "name": "destination_longitude", "required": true, "type": "number"}, {"in": "query", "name": "via", "type": "string"}, {"enum": ["driving", "walking", "cycling"], "in": "query", "name": "mode", "type": "string"}, {"in": "query", "name": "avoid_tolls", "type": "boolean"}, {"in": "query", "name": "avoid_highways", "type": "boolean"}, {"in": "query", "name": "avoid_stairs", "type": "boolean"}, {"in": "query", "name": "depart_at", "type": "string"}, {"enum": ["summary", "steps", "full"], "in": "query", "name": "detail", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-eta": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-eta", "method": "GET", "params": [{"description": "Origin latitude", "in": "query", "name": "origin_latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Origin longitude", "in": "query", "name": "origin_longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Destination latitude", "in": "query", "name": "destination_latitude", "required": true, "type": "number", "x-example": 37.8199}, {"description": "Destination longitude", "in": "query", "name": "destination_longitude", "required": true, "type": "number", "x-example": -122.4783}, {"description": "Travel mode. Defaults to driving.", "enum": ["driving", "walking"], "in": "query", "name": "mode", "type": "string", "x-example": "driving"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/eta", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin_latitude", "required": true, "type": "number"}, {"in": "query", "name": "origin_longitude", "required": true, "type": "number"}, {"in": "query", "name": "destination_latitude", "required": true, "type": "number"}, {"in": "query", "name": "destination_longitude", "required": true, "type": "number"}, {"enum": ["driving", "walking"], "in": "query", "name": "mode", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guide": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guide", "method": "GET", "params": [{"description": "Guide id: from the guides home, a publisher page, a place's guide_ids, or the curated= value in a maps.apple.com/guides URL", "in": "query", "name": "guide_id", "required": true, "type": "string", "x-example": "13100041759208417726"}, {"description": "Display language as a BCP 47 tag, e.g. en-US, fr-FR. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides/guide", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "guide_id", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guides": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guides", "method": "GET", "params": [{"description": "City id from /apple-maps/guides/cities. Omit for the Worldwide guides home.", "in": "query", "name": "city_id", "type": "string", "x-example": "8077516530309122779"}, {"description": "Display language as a BCP 47 tag, e.g. en-US, fr-FR. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guides-cities": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guides-cities", "method": "GET", "params": [{"description": "Display language as a BCP 47 tag, e.g. en-US, fr-FR. Region and city names follow it. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides/cities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guides-lookup": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guides-lookup", "method": "GET", "params": [{"description": "Comma-separated Apple guide ids, 1 to 20", "in": "query", "name": "guide_ids", "required": true, "type": "string", "x-example": "13100041759208417726,17954826775154719886"}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "guide_ids", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guides-nearby": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guides-nearby", "method": "GET", "params": [{"description": "Latitude of the area", "in": "query", "name": "latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Longitude of the area", "in": "query", "name": "longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Viewport size in degrees around the center. Defaults to 0.05; minimum 0.001, maximum 5.", "in": "query", "name": "span", "type": "number", "x-example": 0.05}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides/nearby", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}, {"in": "query", "name": "span", "type": "number"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guides-publisher": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guides-publisher", "method": "GET", "params": [{"description": "Publisher id: from the guides home or publishers list, a guide's publisher.id, or the publisher= value in a maps.apple.com/guides URL", "in": "query", "name": "publisher_id", "required": true, "type": "string", "x-example": "1706564968711360917"}, {"description": "Restrict to one city: an id from this publisher's own cities list", "in": "query", "name": "city_id", "type": "string", "x-example": "18366846785603624515"}, {"description": "Display language as a BCP 47 tag, e.g. en-US, fr-FR. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides/publisher", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "publisher_id", "required": true, "type": "string"}, {"in": "query", "name": "city_id", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-guides-publishers": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-guides-publishers", "method": "GET", "params": [{"description": "City id from /apple-maps/guides/cities. Omit for the Worldwide publisher list.", "in": "query", "name": "city_id", "type": "string", "x-example": "8077516530309122779"}, {"description": "Display language as a BCP 47 tag, e.g. en-US, fr-FR. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/guides/publishers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_id", "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-place": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-place", "method": "GET", "params": [{"description": "Apple place ID: external form (I594FECA0B369D14A) or numeric id from a search result", "in": "query", "name": "place_id", "required": true, "type": "string", "x-example": "I594FECA0B369D14A"}, {"description": "Display language as a BCP 47 tag, e.g. en-US, ja-JP, de-DE. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code selecting Apple's regional catalog. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/place", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place_id", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-place-photos": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-place-photos", "method": "GET", "params": [{"description": "Apple place ID (external I... form or numeric id)", "in": "query", "name": "place_id", "required": true, "type": "string", "x-example": "I594FECA0B369D14A"}, {"description": "Display language as a BCP 47 tag, e.g. en-US. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/place/photos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place_id", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-places": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-places", "method": "GET", "params": [{"description": "Comma-separated Apple place ids, 1 to 20", "in": "query", "name": "place_ids", "required": true, "type": "string", "x-example": "I594FECA0B369D14A,243355970509228267"}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/places", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place_ids", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-reverse-geocode": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-reverse-geocode", "method": "GET", "params": [{"description": "Latitude to reverse-geocode", "in": "query", "name": "latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Longitude to reverse-geocode", "in": "query", "name": "longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Display language as a BCP 47 tag. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/reverse-geocode", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-search": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-search", "method": "GET", "params": [{"description": "Keyword, business name, category, or street address to search for", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "coffee"}, {"description": "Search center latitude", "in": "query", "name": "latitude", "required": true, "type": "number", "x-example": 37.7749}, {"description": "Search center longitude", "in": "query", "name": "longitude", "required": true, "type": "number", "x-example": -122.4194}, {"description": "Search viewport size in degrees of latitude/longitude around the center. Defaults to 0.05 (roughly a 5km box); minimum 0.001, maximum 5.", "in": "query", "name": "span", "type": "number", "x-example": 0.05}, {"description": "Max places returned. Defaults to 25, maximum 100.", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Display language as a BCP 47 tag, e.g. en-US, ja-JP, de-DE. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code selecting Apple's regional catalog. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}, {"description": "Comma-separated filter keys from the filters block of an unfiltered search for the same query and area, e.g. OPEN_NOW, TOP_RATED, FEATURED_IN_GUIDES, PRICE_RANGE_MODERATE, modern_pizza_restaurant, ACCEPTS_CREDIT_CARDS. Unknown keys return 400 listing the available keys. Costs a second upstream search.", "in": "query", "name": "filters", "type": "string", "x-example": "OPEN_NOW,modern_pizza_restaurant"}, {"description": "Result order. Costs a second upstream search.", "enum": ["best_match", "distance", "ratings"], "in": "query", "name": "sort", "type": "string", "x-example": "ratings"}], "path": "/apple-maps/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "latitude", "required": true, "type": "number"}, {"in": "query", "name": "longitude", "required": true, "type": "number"}, {"in": "query", "name": "span", "type": "number"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "filters", "type": "string"}, {"enum": ["best_match", "distance", "ratings"], "in": "query", "name": "sort", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-transit-departures": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-transit-departures", "method": "GET", "params": [{"description": "Apple place ID of a transit stop or station (external I... form or numeric id)", "in": "query", "name": "place_id", "required": true, "type": "string", "x-example": "5261664738367631956"}, {"description": "Display language as a BCP 47 tag, e.g. en-US. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/transit-departures", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place_id", "required": true, "type": "string"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "apple-maps-venue-browse": {"bodyParam": null, "bodyRequired": false, "id": "apple-maps-venue-browse", "method": "GET", "params": [{"description": "Apple place ID of the venue (external I... form or numeric id)", "in": "query", "name": "place_id", "required": true, "type": "string", "x-example": "14643260860569849804"}, {"description": "Directory category or subcategory to browse, by name (case-insensitive) or key from the venue's directory. Omit to list the directory only.", "in": "query", "name": "category", "type": "string", "x-example": "Clothes"}, {"description": "Max places returned. Defaults to 25, maximum 100.", "in": "query", "name": "limit", "type": "integer", "x-example": 25}, {"description": "Display language as a BCP 47 tag, e.g. en-US. Defaults to en-US.", "in": "query", "name": "lang", "type": "string", "x-example": "en-US"}, {"description": "Two-letter ISO 3166-1 country code. Defaults to US.", "in": "query", "name": "country", "type": "string", "x-example": "US"}], "path": "/apple-maps/venue/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "place_id", "required": true, "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "lang", "type": "string"}, {"in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["apple-maps-autocomplete", "apple-maps-categories", "apple-maps-category-search", "apple-maps-directions", "apple-maps-eta", "apple-maps-guide", "apple-maps-guides", "apple-maps-guides-cities", "apple-maps-guides-lookup", "apple-maps-guides-nearby", "apple-maps-guides-publisher", "apple-maps-guides-publishers", "apple-maps-place", "apple-maps-place-photos", "apple-maps-places", "apple-maps-reverse-geocode", "apple-maps-search", "apple-maps-transit-departures", "apple-maps-venue-browse"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-apple-maps-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('autocomplete') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-autocomplete', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-categories', params, response_type: response_type)
      end
      define_method('category_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-category-search', params, response_type: response_type)
      end
      define_method('directions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-directions', params, response_type: response_type)
      end
      define_method('eta') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-eta', params, response_type: response_type)
      end
      define_method('guides') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-guides', params, response_type: response_type)
      end
      define_method('guides_cities') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-guides-cities', params, response_type: response_type)
      end
      define_method('guide') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-guide', params, response_type: response_type)
      end
      define_method('guides_lookup') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-guides-lookup', params, response_type: response_type)
      end
      define_method('guides_nearby') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-guides-nearby', params, response_type: response_type)
      end
      define_method('guides_publisher') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-guides-publisher', params, response_type: response_type)
      end
      define_method('guides_publishers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-guides-publishers', params, response_type: response_type)
      end
      define_method('place') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-place', params, response_type: response_type)
      end
      define_method('place_photos') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-place-photos', params, response_type: response_type)
      end
      define_method('places') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-places', params, response_type: response_type)
      end
      define_method('reverse_geocode') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-reverse-geocode', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-search', params, response_type: response_type)
      end
      define_method('transit_departures') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-transit-departures', params, response_type: response_type)
      end
      define_method('venue_browse') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('apple-maps-venue-browse', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
