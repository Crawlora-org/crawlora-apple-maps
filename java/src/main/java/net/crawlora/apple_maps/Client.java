package net.crawlora.apple_maps;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Apple Maps endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 19;
    public static final List<String> OPERATION_IDS = List.of(
            "apple-maps-autocomplete",
            "apple-maps-categories",
            "apple-maps-category-search",
            "apple-maps-directions",
            "apple-maps-eta",
            "apple-maps-guide",
            "apple-maps-guides",
            "apple-maps-guides-cities",
            "apple-maps-guides-lookup",
            "apple-maps-guides-nearby",
            "apple-maps-guides-publisher",
            "apple-maps-guides-publishers",
            "apple-maps-place",
            "apple-maps-place-photos",
            "apple-maps-places",
            "apple-maps-reverse-geocode",
            "apple-maps-search",
            "apple-maps-transit-departures",
            "apple-maps-venue-browse"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("apple-maps-autocomplete", new Operation("apple-maps-autocomplete", "GET", "/apple-maps/autocomplete", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("latitude", new Param("latitude", "query", true, "number", List.of(), "csv")), Map.entry("longitude", new Param("longitude", "query", true, "number", List.of(), "csv")), Map.entry("span", new Param("span", "query", false, "number", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-categories", new Operation("apple-maps-categories", "GET", "/apple-maps/categories", Map.ofEntries(Map.entry("latitude", new Param("latitude", "query", true, "number", List.of(), "csv")), Map.entry("longitude", new Param("longitude", "query", true, "number", List.of(), "csv")), Map.entry("span", new Param("span", "query", false, "number", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-category-search", new Operation("apple-maps-category-search", "GET", "/apple-maps/category-search", Map.ofEntries(Map.entry("category", new Param("category", "query", true, "string", List.of(), "csv")), Map.entry("latitude", new Param("latitude", "query", true, "number", List.of(), "csv")), Map.entry("longitude", new Param("longitude", "query", true, "number", List.of(), "csv")), Map.entry("span", new Param("span", "query", false, "number", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("filters", new Param("filters", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("best_match", "distance", "ratings"), "csv"))), List.of("application/json")));
        operations.put("apple-maps-directions", new Operation("apple-maps-directions", "GET", "/apple-maps/directions", Map.ofEntries(Map.entry("origin_latitude", new Param("origin_latitude", "query", true, "number", List.of(), "csv")), Map.entry("origin_longitude", new Param("origin_longitude", "query", true, "number", List.of(), "csv")), Map.entry("destination_latitude", new Param("destination_latitude", "query", true, "number", List.of(), "csv")), Map.entry("destination_longitude", new Param("destination_longitude", "query", true, "number", List.of(), "csv")), Map.entry("via", new Param("via", "query", false, "string", List.of(), "csv")), Map.entry("mode", new Param("mode", "query", false, "string", List.of("driving", "walking", "cycling"), "csv")), Map.entry("avoid_tolls", new Param("avoid_tolls", "query", false, "boolean", List.of(), "csv")), Map.entry("avoid_highways", new Param("avoid_highways", "query", false, "boolean", List.of(), "csv")), Map.entry("avoid_stairs", new Param("avoid_stairs", "query", false, "boolean", List.of(), "csv")), Map.entry("depart_at", new Param("depart_at", "query", false, "string", List.of(), "csv")), Map.entry("detail", new Param("detail", "query", false, "string", List.of("summary", "steps", "full"), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-eta", new Operation("apple-maps-eta", "GET", "/apple-maps/eta", Map.ofEntries(Map.entry("origin_latitude", new Param("origin_latitude", "query", true, "number", List.of(), "csv")), Map.entry("origin_longitude", new Param("origin_longitude", "query", true, "number", List.of(), "csv")), Map.entry("destination_latitude", new Param("destination_latitude", "query", true, "number", List.of(), "csv")), Map.entry("destination_longitude", new Param("destination_longitude", "query", true, "number", List.of(), "csv")), Map.entry("mode", new Param("mode", "query", false, "string", List.of("driving", "walking"), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-guides", new Operation("apple-maps-guides", "GET", "/apple-maps/guides", Map.ofEntries(Map.entry("city_id", new Param("city_id", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-guides-cities", new Operation("apple-maps-guides-cities", "GET", "/apple-maps/guides/cities", Map.ofEntries(Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-guide", new Operation("apple-maps-guide", "GET", "/apple-maps/guides/guide", Map.ofEntries(Map.entry("guide_id", new Param("guide_id", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-guides-lookup", new Operation("apple-maps-guides-lookup", "GET", "/apple-maps/guides/lookup", Map.ofEntries(Map.entry("guide_ids", new Param("guide_ids", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-guides-nearby", new Operation("apple-maps-guides-nearby", "GET", "/apple-maps/guides/nearby", Map.ofEntries(Map.entry("latitude", new Param("latitude", "query", true, "number", List.of(), "csv")), Map.entry("longitude", new Param("longitude", "query", true, "number", List.of(), "csv")), Map.entry("span", new Param("span", "query", false, "number", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-guides-publisher", new Operation("apple-maps-guides-publisher", "GET", "/apple-maps/guides/publisher", Map.ofEntries(Map.entry("publisher_id", new Param("publisher_id", "query", true, "string", List.of(), "csv")), Map.entry("city_id", new Param("city_id", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-guides-publishers", new Operation("apple-maps-guides-publishers", "GET", "/apple-maps/guides/publishers", Map.ofEntries(Map.entry("city_id", new Param("city_id", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-place", new Operation("apple-maps-place", "GET", "/apple-maps/place", Map.ofEntries(Map.entry("place_id", new Param("place_id", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-place-photos", new Operation("apple-maps-place-photos", "GET", "/apple-maps/place/photos", Map.ofEntries(Map.entry("place_id", new Param("place_id", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-places", new Operation("apple-maps-places", "GET", "/apple-maps/places", Map.ofEntries(Map.entry("place_ids", new Param("place_ids", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-reverse-geocode", new Operation("apple-maps-reverse-geocode", "GET", "/apple-maps/reverse-geocode", Map.ofEntries(Map.entry("latitude", new Param("latitude", "query", true, "number", List.of(), "csv")), Map.entry("longitude", new Param("longitude", "query", true, "number", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-search", new Operation("apple-maps-search", "GET", "/apple-maps/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("latitude", new Param("latitude", "query", true, "number", List.of(), "csv")), Map.entry("longitude", new Param("longitude", "query", true, "number", List.of(), "csv")), Map.entry("span", new Param("span", "query", false, "number", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv")), Map.entry("filters", new Param("filters", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("best_match", "distance", "ratings"), "csv"))), List.of("application/json")));
        operations.put("apple-maps-transit-departures", new Operation("apple-maps-transit-departures", "GET", "/apple-maps/transit-departures", Map.ofEntries(Map.entry("place_id", new Param("place_id", "query", true, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("apple-maps-venue-browse", new Operation("apple-maps-venue-browse", "GET", "/apple-maps/venue/browse", Map.ofEntries(Map.entry("place_id", new Param("place_id", "query", true, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Apple Maps operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object autocomplete(Map<String, ?> params) { return request("apple-maps-autocomplete", params); }
    public Object categories(Map<String, ?> params) { return request("apple-maps-categories", params); }
    public Object categorySearch(Map<String, ?> params) { return request("apple-maps-category-search", params); }
    public Object directions(Map<String, ?> params) { return request("apple-maps-directions", params); }
    public Object eta(Map<String, ?> params) { return request("apple-maps-eta", params); }
    public Object guides(Map<String, ?> params) { return request("apple-maps-guides", params); }
    public Object guidesCities(Map<String, ?> params) { return request("apple-maps-guides-cities", params); }
    public Object guide(Map<String, ?> params) { return request("apple-maps-guide", params); }
    public Object guidesLookup(Map<String, ?> params) { return request("apple-maps-guides-lookup", params); }
    public Object guidesNearby(Map<String, ?> params) { return request("apple-maps-guides-nearby", params); }
    public Object guidesPublisher(Map<String, ?> params) { return request("apple-maps-guides-publisher", params); }
    public Object guidesPublishers(Map<String, ?> params) { return request("apple-maps-guides-publishers", params); }
    public Object place(Map<String, ?> params) { return request("apple-maps-place", params); }
    public Object placePhotos(Map<String, ?> params) { return request("apple-maps-place-photos", params); }
    public Object places(Map<String, ?> params) { return request("apple-maps-places", params); }
    public Object reverseGeocode(Map<String, ?> params) { return request("apple-maps-reverse-geocode", params); }
    public Object search(Map<String, ?> params) { return request("apple-maps-search", params); }
    public Object transitDepartures(Map<String, ?> params) { return request("apple-maps-transit-departures", params); }
    public Object venueBrowse(Map<String, ?> params) { return request("apple-maps-venue-browse", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
