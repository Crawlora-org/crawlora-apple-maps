import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class AppleMapsClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-apple-maps-js/0.1.0" });
    this["autocomplete"] = (...args) => this.request("apple-maps-autocomplete", ...args);
    this["categories"] = (...args) => this.request("apple-maps-categories", ...args);
    this["categorySearch"] = (...args) => this.request("apple-maps-category-search", ...args);
    this["directions"] = (...args) => this.request("apple-maps-directions", ...args);
    this["eta"] = (...args) => this.request("apple-maps-eta", ...args);
    this["guides"] = (...args) => this.request("apple-maps-guides", ...args);
    this["guidesCities"] = (...args) => this.request("apple-maps-guides-cities", ...args);
    this["guide"] = (...args) => this.request("apple-maps-guide", ...args);
    this["guidesLookup"] = (...args) => this.request("apple-maps-guides-lookup", ...args);
    this["guidesNearby"] = (...args) => this.request("apple-maps-guides-nearby", ...args);
    this["guidesPublisher"] = (...args) => this.request("apple-maps-guides-publisher", ...args);
    this["guidesPublishers"] = (...args) => this.request("apple-maps-guides-publishers", ...args);
    this["place"] = (...args) => this.request("apple-maps-place", ...args);
    this["placePhotos"] = (...args) => this.request("apple-maps-place-photos", ...args);
    this["places"] = (...args) => this.request("apple-maps-places", ...args);
    this["reverseGeocode"] = (...args) => this.request("apple-maps-reverse-geocode", ...args);
    this["search"] = (...args) => this.request("apple-maps-search", ...args);
    this["transitDepartures"] = (...args) => this.request("apple-maps-transit-departures", ...args);
    this["venueBrowse"] = (...args) => this.request("apple-maps-venue-browse", ...args);
  }
}

export { AppleMapsClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default AppleMapsClient;
