import { AppleMapsClient } from "../src/index.js";

const client = new AppleMapsClient({ apiKey: "test-key" });
void client.autocomplete({"query": "sample", "latitude": 1, "longitude": 1});
void client.request("apple-maps-autocomplete", {"query": "sample", "latitude": 1, "longitude": 1});
const streamResponse: Promise<Response> = client.request("apple-maps-autocomplete", {"query": "sample", "latitude": 1, "longitude": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("apple-maps-autocomplete", {"query": "sample", "latitude": 1, "longitude": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.autocomplete({"query": "sample", "latitude": 1, "longitude": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("apple-maps-autocomplete", {"query": "sample", "latitude": 1, "longitude": 1, "span": 1, "lang": "sample", "country": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("apple-maps-autocomplete", {"query": "sample", "latitude": 1, "longitude": 1}, { responseType: "text" });
void rawText;


void client.guides();
void client.request("apple-maps-guides");
// @ts-expect-error The selected operation requires its documented params.
void client.autocomplete();
