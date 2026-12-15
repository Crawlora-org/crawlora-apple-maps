import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class AppleMapsClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  autocomplete(params: OperationParamsMap["apple-maps-autocomplete"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params: OperationParamsMap["apple-maps-categories"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categorySearch(params: OperationParamsMap["apple-maps-category-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  directions(params: OperationParamsMap["apple-maps-directions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eta(params: OperationParamsMap["apple-maps-eta"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guides(params?: OperationParamsMap["apple-maps-guides"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guidesCities(params?: OperationParamsMap["apple-maps-guides-cities"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guide(params: OperationParamsMap["apple-maps-guide"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guidesLookup(params: OperationParamsMap["apple-maps-guides-lookup"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guidesNearby(params: OperationParamsMap["apple-maps-guides-nearby"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guidesPublisher(params: OperationParamsMap["apple-maps-guides-publisher"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  guidesPublishers(params?: OperationParamsMap["apple-maps-guides-publishers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  place(params: OperationParamsMap["apple-maps-place"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  placePhotos(params: OperationParamsMap["apple-maps-place-photos"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  places(params: OperationParamsMap["apple-maps-places"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  reverseGeocode(params: OperationParamsMap["apple-maps-reverse-geocode"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["apple-maps-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  transitDepartures(params: OperationParamsMap["apple-maps-transit-departures"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  venueBrowse(params: OperationParamsMap["apple-maps-venue-browse"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  autocomplete(params: OperationParamsMap["apple-maps-autocomplete"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params: OperationParamsMap["apple-maps-categories"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categorySearch(params: OperationParamsMap["apple-maps-category-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  directions(params: OperationParamsMap["apple-maps-directions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eta(params: OperationParamsMap["apple-maps-eta"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guides(params?: OperationParamsMap["apple-maps-guides"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guidesCities(params?: OperationParamsMap["apple-maps-guides-cities"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guide(params: OperationParamsMap["apple-maps-guide"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guidesLookup(params: OperationParamsMap["apple-maps-guides-lookup"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guidesNearby(params: OperationParamsMap["apple-maps-guides-nearby"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guidesPublisher(params: OperationParamsMap["apple-maps-guides-publisher"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  guidesPublishers(params?: OperationParamsMap["apple-maps-guides-publishers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  place(params: OperationParamsMap["apple-maps-place"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  placePhotos(params: OperationParamsMap["apple-maps-place-photos"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  places(params: OperationParamsMap["apple-maps-places"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  reverseGeocode(params: OperationParamsMap["apple-maps-reverse-geocode"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["apple-maps-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  transitDepartures(params: OperationParamsMap["apple-maps-transit-departures"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  venueBrowse(params: OperationParamsMap["apple-maps-venue-browse"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  autocomplete(...args: OperationRequestArgs<"apple-maps-autocomplete">): Promise<OperationResponseMap["apple-maps-autocomplete"]>;
  categories(...args: OperationRequestArgs<"apple-maps-categories">): Promise<OperationResponseMap["apple-maps-categories"]>;
  categorySearch(...args: OperationRequestArgs<"apple-maps-category-search">): Promise<OperationResponseMap["apple-maps-category-search"]>;
  directions(...args: OperationRequestArgs<"apple-maps-directions">): Promise<OperationResponseMap["apple-maps-directions"]>;
  eta(...args: OperationRequestArgs<"apple-maps-eta">): Promise<OperationResponseMap["apple-maps-eta"]>;
  guides(...args: OperationRequestArgs<"apple-maps-guides">): Promise<OperationResponseMap["apple-maps-guides"]>;
  guidesCities(...args: OperationRequestArgs<"apple-maps-guides-cities">): Promise<OperationResponseMap["apple-maps-guides-cities"]>;
  guide(...args: OperationRequestArgs<"apple-maps-guide">): Promise<OperationResponseMap["apple-maps-guide"]>;
  guidesLookup(...args: OperationRequestArgs<"apple-maps-guides-lookup">): Promise<OperationResponseMap["apple-maps-guides-lookup"]>;
  guidesNearby(...args: OperationRequestArgs<"apple-maps-guides-nearby">): Promise<OperationResponseMap["apple-maps-guides-nearby"]>;
  guidesPublisher(...args: OperationRequestArgs<"apple-maps-guides-publisher">): Promise<OperationResponseMap["apple-maps-guides-publisher"]>;
  guidesPublishers(...args: OperationRequestArgs<"apple-maps-guides-publishers">): Promise<OperationResponseMap["apple-maps-guides-publishers"]>;
  place(...args: OperationRequestArgs<"apple-maps-place">): Promise<OperationResponseMap["apple-maps-place"]>;
  placePhotos(...args: OperationRequestArgs<"apple-maps-place-photos">): Promise<OperationResponseMap["apple-maps-place-photos"]>;
  places(...args: OperationRequestArgs<"apple-maps-places">): Promise<OperationResponseMap["apple-maps-places"]>;
  reverseGeocode(...args: OperationRequestArgs<"apple-maps-reverse-geocode">): Promise<OperationResponseMap["apple-maps-reverse-geocode"]>;
  search(...args: OperationRequestArgs<"apple-maps-search">): Promise<OperationResponseMap["apple-maps-search"]>;
  transitDepartures(...args: OperationRequestArgs<"apple-maps-transit-departures">): Promise<OperationResponseMap["apple-maps-transit-departures"]>;
  venueBrowse(...args: OperationRequestArgs<"apple-maps-venue-browse">): Promise<OperationResponseMap["apple-maps-venue-browse"]>;
}
export { AppleMapsClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default AppleMapsClient;
