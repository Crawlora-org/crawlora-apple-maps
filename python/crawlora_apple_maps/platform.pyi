from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsVenueBrowseResponseDoc = TypedDict('ModelApplemapsVenueBrowseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsVenueBrowseResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsVenueBrowseResponse = TypedDict('ModelApplemapsVenueBrowseResponse', {
    'category': NotRequired[str],
    'directory': NotRequired[list[ModelApplemapsVenueDirectory]],
    'levels': NotRequired[list[ModelApplemapsVenueLevel]],
    'places': NotRequired[list[ModelApplemapsPlace]],
    'total_found': NotRequired[int],
    'venue': NotRequired[ModelApplemapsPlaceRef],
}, total=False)

ModelApplemapsPlaceRef = TypedDict('ModelApplemapsPlaceRef', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelApplemapsPlace = TypedDict('ModelApplemapsPlace', {
    'address': NotRequired[str],
    'address_info': NotRequired[ModelApplemapsAddress],
    'alt_phones': NotRequired[list[str]],
    'categories': NotRequired[list[ModelApplemapsCategory]],
    'category': NotRequired[str],
    'hours': NotRequired[list[ModelApplemapsDayHours]],
    'hours_type': NotRequired[str],
    'id': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'phone': NotRequired[str],
    'photo_url': NotRequired[str],
    'place_id': NotRequired[str],
    'price_level': NotRequired[int],
    'price_max': NotRequired[int],
    'price_symbol': NotRequired[str],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'rating_max': NotRequired[int],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'website': NotRequired[str],
}, total=False)

ModelApplemapsDayHours = TypedDict('ModelApplemapsDayHours', {
    'close': NotRequired[str],
    'day': NotRequired[str],
    'open': NotRequired[str],
}, total=False)

ModelApplemapsCategory = TypedDict('ModelApplemapsCategory', {
    'id': NotRequired[str],
    'level': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelApplemapsAddress = TypedDict('ModelApplemapsAddress', {
    'city': NotRequired[str],
    'country': NotRequired[str],
    'country_code': NotRequired[str],
    'county': NotRequired[str],
    'neighborhood': NotRequired[str],
    'postal_code': NotRequired[str],
    'state': NotRequired[str],
    'state_code': NotRequired[str],
    'street': NotRequired[str],
}, total=False)

ModelApplemapsVenueLevel = TypedDict('ModelApplemapsVenueLevel', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'ordinal': NotRequired[int],
    'short_name': NotRequired[str],
}, total=False)

ModelApplemapsVenueDirectory = TypedDict('ModelApplemapsVenueDirectory', {
    'key': NotRequired[str],
    'name': NotRequired[str],
    'subcategories': NotRequired[list[ModelApplemapsVenueDirectoryEntry]],
}, total=False)

ModelApplemapsVenueDirectoryEntry = TypedDict('ModelApplemapsVenueDirectoryEntry', {
    'key': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelApplemapsTransitDeparturesResponseDoc = TypedDict('ModelApplemapsTransitDeparturesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsTransitDeparturesResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsTransitDeparturesResponse = TypedDict('ModelApplemapsTransitDeparturesResponse', {
    'departures': NotRequired[list[ModelApplemapsTransitDeparture]],
    'lines': NotRequired[list[ModelApplemapsTransitLine]],
    'place': NotRequired[ModelApplemapsPlaceRef],
    'stop_name': NotRequired[str],
    'systems': NotRequired[list[ModelApplemapsTransitSystem]],
    'ttl_seconds': NotRequired[int],
}, total=False)

ModelApplemapsTransitSystem = TypedDict('ModelApplemapsTransitSystem', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelApplemapsTransitLine = TypedDict('ModelApplemapsTransitLine', {
    'color': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'shield': NotRequired[str],
    'system': NotRequired[str],
    'type': NotRequired[int],
}, total=False)

ModelApplemapsTransitDeparture = TypedDict('ModelApplemapsTransitDeparture', {
    'direction': NotRequired[str],
    'headsign': NotRequired[str],
    'line': NotRequired[str],
    'line_id': NotRequired[str],
    'live': NotRequired[str],
    'origin': NotRequired[str],
    'scheduled': NotRequired[str],
    'status': NotRequired[str],
    'stop_id': NotRequired[str],
}, total=False)

ModelApplemapsSearchResponseDoc = TypedDict('ModelApplemapsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsSearchResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsSearchResponse = TypedDict('ModelApplemapsSearchResponse', {
    'filters': NotRequired[list[ModelApplemapsFilterGroup]],
    'guides': NotRequired[list[ModelApplemapsGuideSummary]],
    'places': NotRequired[list[ModelApplemapsPlace]],
    'query': NotRequired[str],
    'region': NotRequired[ModelApplemapsRegion],
    'relocated': NotRequired[bool],
    'total_found': NotRequired[int],
    'total_results': NotRequired[int],
}, total=False)

ModelApplemapsRegion = TypedDict('ModelApplemapsRegion', {
    'east': NotRequired[float],
    'north': NotRequired[float],
    'south': NotRequired[float],
    'west': NotRequired[float],
}, total=False)

ModelApplemapsGuideSummary = TypedDict('ModelApplemapsGuideSummary', {
    'description': NotRequired[str],
    'id': NotRequired[str],
    'item_total': NotRequired[int],
    'last_modified': NotRequired[str],
    'photo_url': NotRequired[str],
    'publisher': NotRequired[ModelApplemapsPublisherSummary],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelApplemapsPublisherSummary = TypedDict('ModelApplemapsPublisherSummary', {
    'guide_count': NotRequired[int],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'subtitle': NotRequired[str],
    'url': NotRequired[str],
    'website': NotRequired[str],
}, total=False)

ModelApplemapsFilterGroup = TypedDict('ModelApplemapsFilterGroup', {
    'match': NotRequired[str],
    'name': NotRequired[str],
    'options': NotRequired[list[ModelApplemapsFilterOption]],
    'type': NotRequired[str],
}, total=False)

ModelApplemapsFilterOption = TypedDict('ModelApplemapsFilterOption', {
    'key': NotRequired[str],
    'name': NotRequired[str],
    'selected': NotRequired[bool],
}, total=False)

ModelApplemapsReverseGeocodeResponseDoc = TypedDict('ModelApplemapsReverseGeocodeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsReverseGeocodeResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsReverseGeocodeResponse = TypedDict('ModelApplemapsReverseGeocodeResponse', {
    'address': NotRequired[str],
    'address_info': NotRequired[ModelApplemapsAddress],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'matched_latitude': NotRequired[float],
    'matched_longitude': NotRequired[float],
    'name': NotRequired[str],
    'region': NotRequired[ModelApplemapsRegion],
    'timezone': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelApplemapsPlacesResponseDoc = TypedDict('ModelApplemapsPlacesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsPlacesResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsPlacesResponse = TypedDict('ModelApplemapsPlacesResponse', {
    'not_found': NotRequired[list[str]],
    'places': NotRequired[list[ModelApplemapsPlaceResponse]],
}, total=False)

ModelApplemapsPlaceResponse = TypedDict('ModelApplemapsPlaceResponse', {
    'about': NotRequired[str],
    'accolades': NotRequired[list[ModelApplemapsAccolade]],
    'address': NotRequired[str],
    'address_info': NotRequired[ModelApplemapsAddress],
    'alt_phones': NotRequired[list[str]],
    'amenities': NotRequired[list[ModelApplemapsAmenity]],
    'categories': NotRequired[list[ModelApplemapsCategory]],
    'category': NotRequired[str],
    'claim_url': NotRequired[str],
    'closed_since': NotRequired[str],
    'container_place_id': NotRequired[str],
    'cover_photo_url': NotRequired[str],
    'editorial': NotRequired[list[ModelApplemapsEditorial]],
    'ev_charging': NotRequired[ModelApplemapsEvcharging],
    'facts': NotRequired[list[ModelApplemapsFact]],
    'guide_ids': NotRequired[list[str]],
    'hours': NotRequired[list[ModelApplemapsDayHours]],
    'hours_type': NotRequired[str],
    'id': NotRequired[str],
    'latitude': NotRequired[float],
    'links': NotRequired[list[ModelApplemapsLink]],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'neighborhoods': NotRequired[list[str]],
    'parent_place': NotRequired[ModelApplemapsPlaceRef],
    'phone': NotRequired[str],
    'photo_url': NotRequired[str],
    'photos': NotRequired[list[ModelApplemapsPhoto]],
    'place_id': NotRequired[str],
    'price_level': NotRequired[int],
    'price_max': NotRequired[int],
    'price_symbol': NotRequired[str],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'rating_max': NotRequired[int],
    'related_place_ids': NotRequired[list[str]],
    'reviews': NotRequired[list[ModelApplemapsReview]],
    'service_hours': NotRequired[list[ModelApplemapsServiceHours]],
    'summary_line': NotRequired[str],
    'timezone': NotRequired[str],
    'trailheads': NotRequired[list[ModelApplemapsTrailhead]],
    'transit': NotRequired[ModelApplemapsTransitInfo],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'venue': NotRequired[ModelApplemapsVenue],
    'venue_directory': NotRequired[list[ModelApplemapsVenueDirectory]],
    'website': NotRequired[str],
}, total=False)

ModelApplemapsVenue = TypedDict('ModelApplemapsVenue', {
    'id': NotRequired[str],
    'levels': NotRequired[list[ModelApplemapsVenueLevel]],
    'name': NotRequired[str],
}, total=False)

ModelApplemapsTransitInfo = TypedDict('ModelApplemapsTransitInfo', {
    'departures': NotRequired[list[ModelApplemapsTransitDeparture]],
    'lines': NotRequired[list[ModelApplemapsTransitLine]],
    'stop_name': NotRequired[str],
    'systems': NotRequired[list[ModelApplemapsTransitSystem]],
    'ttl_seconds': NotRequired[int],
}, total=False)

ModelApplemapsTrailhead = TypedDict('ModelApplemapsTrailhead', {
    'category': NotRequired[str],
    'id': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'photo_url': NotRequired[str],
}, total=False)

ModelApplemapsServiceHours = TypedDict('ModelApplemapsServiceHours', {
    'hours': NotRequired[list[ModelApplemapsDayHours]],
    'hours_type': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelApplemapsReview = TypedDict('ModelApplemapsReview', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'rating': NotRequired[float],
    'rating_max': NotRequired[int],
    'source_url': NotRequired[str],
    'text': NotRequired[str],
    'time': NotRequired[str],
}, total=False)

ModelApplemapsPhoto = TypedDict('ModelApplemapsPhoto', {
    'category': NotRequired[str],
    'height': NotRequired[int],
    'id': NotRequired[str],
    'url': NotRequired[str],
    'width': NotRequired[int],
}, total=False)

ModelApplemapsLink = TypedDict('ModelApplemapsLink', {
    'source': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelApplemapsFact = TypedDict('ModelApplemapsFact', {
    'title': NotRequired[str],
    'type': NotRequired[str],
    'unit': NotRequired[str],
    'value': NotRequired[float],
}, total=False)

ModelApplemapsEvcharging = TypedDict('ModelApplemapsEvcharging', {
    'available': NotRequired[int],
    'plugs': NotRequired[list[ModelApplemapsEvplug]],
    'status': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelApplemapsEvplug = TypedDict('ModelApplemapsEvplug', {
    'available': NotRequired[int],
    'connector': NotRequired[str],
    'connector_type': NotRequired[str],
    'power_kw': NotRequired[float],
    'speed': NotRequired[str],
    'status': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelApplemapsEditorial = TypedDict('ModelApplemapsEditorial', {
    'source': NotRequired[str],
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelApplemapsAmenity = TypedDict('ModelApplemapsAmenity', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'present': NotRequired[bool],
}, total=False)

ModelApplemapsAccolade = TypedDict('ModelApplemapsAccolade', {
    'source': NotRequired[str],
    'text': NotRequired[str],
    'vendor': NotRequired[str],
}, total=False)

ModelApplemapsPlacePhotosResponseDoc = TypedDict('ModelApplemapsPlacePhotosResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsPlacePhotosResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsPlacePhotosResponse = TypedDict('ModelApplemapsPlacePhotosResponse', {
    'photos': NotRequired[list[ModelApplemapsPhoto]],
    'place': NotRequired[ModelApplemapsPlaceRef],
    'total': NotRequired[int],
}, total=False)

ModelApplemapsPlaceResponseDoc = TypedDict('ModelApplemapsPlaceResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsPlaceResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsGuidesPublishersResponseDoc = TypedDict('ModelApplemapsGuidesPublishersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsGuidesPublishersResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsGuidesPublishersResponse = TypedDict('ModelApplemapsGuidesPublishersResponse', {
    'city': NotRequired[ModelApplemapsGuideCity],
    'publishers': NotRequired[list[ModelApplemapsPublisherSummary]],
    'scope': NotRequired[str],
}, total=False)

ModelApplemapsGuideCity = TypedDict('ModelApplemapsGuideCity', {
    'country': NotRequired[str],
    'id': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'photo_url': NotRequired[str],
}, total=False)

ModelApplemapsPublisherResponseDoc = TypedDict('ModelApplemapsPublisherResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsPublisherResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsPublisherResponse = TypedDict('ModelApplemapsPublisherResponse', {
    'cities': NotRequired[list[ModelApplemapsGuideCity]],
    'city_filter': NotRequired[ModelApplemapsGuideCity],
    'guide_count': NotRequired[int],
    'guides': NotRequired[list[ModelApplemapsGuideSummary]],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'subtitle': NotRequired[str],
    'url': NotRequired[str],
    'website': NotRequired[str],
}, total=False)

ModelApplemapsGuidesNearbyResponseDoc = TypedDict('ModelApplemapsGuidesNearbyResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsGuidesNearbyResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsGuidesNearbyResponse = TypedDict('ModelApplemapsGuidesNearbyResponse', {
    'city': NotRequired[ModelApplemapsGuideCity],
    'guides': NotRequired[list[ModelApplemapsGuideSummary]],
}, total=False)

ModelApplemapsGuidesLookupResponseDoc = TypedDict('ModelApplemapsGuidesLookupResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsGuidesLookupResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsGuidesLookupResponse = TypedDict('ModelApplemapsGuidesLookupResponse', {
    'guides': NotRequired[list[ModelApplemapsGuideSummary]],
    'not_found': NotRequired[list[str]],
}, total=False)

ModelApplemapsGuideResponseDoc = TypedDict('ModelApplemapsGuideResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsGuideResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsGuideResponse = TypedDict('ModelApplemapsGuideResponse', {
    'description': NotRequired[str],
    'id': NotRequired[str],
    'item_total': NotRequired[int],
    'items': NotRequired[list[ModelApplemapsGuideItem]],
    'last_modified': NotRequired[str],
    'photo_url': NotRequired[str],
    'photos': NotRequired[list[ModelApplemapsPhoto]],
    'publisher': NotRequired[ModelApplemapsPublisherSummary],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelApplemapsGuideItem = TypedDict('ModelApplemapsGuideItem', {
    'description': NotRequired[str],
    'photo_url': NotRequired[str],
    'place': NotRequired[ModelApplemapsPlace],
}, total=False)

ModelApplemapsGuidesCitiesResponseDoc = TypedDict('ModelApplemapsGuidesCitiesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsGuidesCitiesResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsGuidesCitiesResponse = TypedDict('ModelApplemapsGuidesCitiesResponse', {
    'regions': NotRequired[list[ModelApplemapsGuideRegion]],
}, total=False)

ModelApplemapsGuideRegion = TypedDict('ModelApplemapsGuideRegion', {
    'cities': NotRequired[list[ModelApplemapsGuideCity]],
    'name': NotRequired[str],
}, total=False)

ModelApplemapsGuidesHomeResponseDoc = TypedDict('ModelApplemapsGuidesHomeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsGuidesHomeResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsGuidesHomeResponse = TypedDict('ModelApplemapsGuidesHomeResponse', {
    'city': NotRequired[ModelApplemapsGuideCity],
    'featured': NotRequired[list[ModelApplemapsGuideSummary]],
    'scope': NotRequired[str],
    'sections': NotRequired[list[ModelApplemapsGuideSection]],
}, total=False)

ModelApplemapsGuideSection = TypedDict('ModelApplemapsGuideSection', {
    'cities': NotRequired[list[ModelApplemapsGuideCity]],
    'guides': NotRequired[list[ModelApplemapsGuideSummary]],
    'name': NotRequired[str],
    'publishers': NotRequired[list[ModelApplemapsPublisherSummary]],
    'type': NotRequired[str],
}, total=False)

ModelApplemapsEtaResponseDoc = TypedDict('ModelApplemapsEtaResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsEtaresponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsEtaresponse = TypedDict('ModelApplemapsEtaresponse', {
    'destination': NotRequired[ModelApplemapsLatLng],
    'etas': NotRequired[list[ModelApplemapsEta]],
    'origin': NotRequired[ModelApplemapsLatLng],
}, total=False)

ModelApplemapsLatLng = TypedDict('ModelApplemapsLatLng', {
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

ModelApplemapsEta = TypedDict('ModelApplemapsEta', {
    'distance_meters': NotRequired[int],
    'duration_historic_seconds': NotRequired[int],
    'duration_seconds': NotRequired[int],
    'duration_static_seconds': NotRequired[int],
    'transport': NotRequired[str],
}, total=False)

ModelApplemapsDirectionsResponseDoc = TypedDict('ModelApplemapsDirectionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsDirectionsResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsDirectionsResponse = TypedDict('ModelApplemapsDirectionsResponse', {
    'depart_at': NotRequired[str],
    'destination': NotRequired[ModelApplemapsLatLng],
    'mode': NotRequired[str],
    'origin': NotRequired[ModelApplemapsLatLng],
    'routes': NotRequired[list[ModelApplemapsRoute]],
    'via': NotRequired[list[ModelApplemapsLatLng]],
}, total=False)

ModelApplemapsRoute = TypedDict('ModelApplemapsRoute', {
    'avoids_highways': NotRequired[bool],
    'avoids_tolls': NotRequired[bool],
    'description': NotRequired[str],
    'distance_meters': NotRequired[int],
    'duration_freeflow_seconds': NotRequired[int],
    'duration_historic_seconds': NotRequired[int],
    'duration_seconds': NotRequired[int],
    'legs': NotRequired[list[ModelApplemapsRouteLeg]],
    'name': NotRequired[str],
    'traffic': NotRequired[str],
    'transport': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelApplemapsRouteLeg = TypedDict('ModelApplemapsRouteLeg', {
    'distance_meters': NotRequired[int],
    'duration_seconds': NotRequired[int],
    'name': NotRequired[str],
    'path': NotRequired[list[list[float]]],
    'steps': NotRequired[list[ModelApplemapsRouteStep]],
}, total=False)

ModelApplemapsRouteStep = TypedDict('ModelApplemapsRouteStep', {
    'distance_meters': NotRequired[int],
    'duration_seconds': NotRequired[int],
    'index': NotRequired[int],
    'instruction': NotRequired[str],
    'maneuver': NotRequired[str],
    'road': NotRequired[str],
    'shield': NotRequired[str],
}, total=False)

ModelApplemapsCategoriesResponseDoc = TypedDict('ModelApplemapsCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsCategoriesResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsCategoriesResponse = TypedDict('ModelApplemapsCategoriesResponse', {
    'categories': NotRequired[list[ModelApplemapsBrowseCategory]],
}, total=False)

ModelApplemapsBrowseCategory = TypedDict('ModelApplemapsBrowseCategory', {
    'key': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelApplemapsAutocompleteResponseDoc = TypedDict('ModelApplemapsAutocompleteResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelApplemapsAutocompleteResponse],
    'msg': NotRequired[Any],
}, total=False)

ModelApplemapsAutocompleteResponse = TypedDict('ModelApplemapsAutocompleteResponse', {
    'query': NotRequired[str],
    'suggestions': NotRequired[list[ModelApplemapsSuggestion]],
}, total=False)

ModelApplemapsSuggestion = TypedDict('ModelApplemapsSuggestion', {
    'detail': NotRequired[str],
    'id': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'place': NotRequired[ModelApplemapsPlace],
    'place_id': NotRequired[str],
    'query': NotRequired[str],
    'text': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

AppleMapsAutocompleteResponse = ModelApplemapsAutocompleteResponseDoc
AppleMapsAutocompleteParams = TypedDict('AppleMapsAutocompleteParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsCategoriesResponse = ModelApplemapsCategoriesResponseDoc
AppleMapsCategoriesParams = TypedDict('AppleMapsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsCategorySearchResponse = ModelApplemapsSearchResponseDoc
AppleMapsCategorySearchParams = TypedDict('AppleMapsCategorySearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[str],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'limit': NotRequired[int],
    'lang': NotRequired[str],
    'country': NotRequired[str],
    'filters': NotRequired[str],
    'sort': NotRequired[Literal['best_match', 'distance', 'ratings']],
}, total=False)

AppleMapsDirectionsResponse = ModelApplemapsDirectionsResponseDoc
AppleMapsDirectionsParams = TypedDict('AppleMapsDirectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'origin_latitude': Required[float],
    'origin_longitude': Required[float],
    'destination_latitude': Required[float],
    'destination_longitude': Required[float],
    'via': NotRequired[str],
    'mode': NotRequired[Literal['driving', 'walking', 'cycling']],
    'avoid_tolls': NotRequired[bool],
    'avoid_highways': NotRequired[bool],
    'avoid_stairs': NotRequired[bool],
    'depart_at': NotRequired[str],
    'detail': NotRequired[Literal['summary', 'steps', 'full']],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsEtaResponse = ModelApplemapsEtaResponseDoc
AppleMapsEtaParams = TypedDict('AppleMapsEtaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'origin_latitude': Required[float],
    'origin_longitude': Required[float],
    'destination_latitude': Required[float],
    'destination_longitude': Required[float],
    'mode': NotRequired[Literal['driving', 'walking']],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesResponse = ModelApplemapsGuidesHomeResponseDoc
AppleMapsGuidesParams = TypedDict('AppleMapsGuidesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_id': NotRequired[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesCitiesResponse = ModelApplemapsGuidesCitiesResponseDoc
AppleMapsGuidesCitiesParams = TypedDict('AppleMapsGuidesCitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuideResponse = ModelApplemapsGuideResponseDoc
AppleMapsGuideParams = TypedDict('AppleMapsGuideParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'guide_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesLookupResponse = ModelApplemapsGuidesLookupResponseDoc
AppleMapsGuidesLookupParams = TypedDict('AppleMapsGuidesLookupParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'guide_ids': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesNearbyResponse = ModelApplemapsGuidesNearbyResponseDoc
AppleMapsGuidesNearbyParams = TypedDict('AppleMapsGuidesNearbyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesPublisherResponse = ModelApplemapsPublisherResponseDoc
AppleMapsGuidesPublisherParams = TypedDict('AppleMapsGuidesPublisherParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'publisher_id': Required[str],
    'city_id': NotRequired[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesPublishersResponse = ModelApplemapsGuidesPublishersResponseDoc
AppleMapsGuidesPublishersParams = TypedDict('AppleMapsGuidesPublishersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_id': NotRequired[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsPlaceResponse = ModelApplemapsPlaceResponseDoc
AppleMapsPlaceParams = TypedDict('AppleMapsPlaceParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'place_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsPlacePhotosResponse = ModelApplemapsPlacePhotosResponseDoc
AppleMapsPlacePhotosParams = TypedDict('AppleMapsPlacePhotosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'place_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsPlacesResponse = ModelApplemapsPlacesResponseDoc
AppleMapsPlacesParams = TypedDict('AppleMapsPlacesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'place_ids': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsReverseGeocodeResponse = ModelApplemapsReverseGeocodeResponseDoc
AppleMapsReverseGeocodeParams = TypedDict('AppleMapsReverseGeocodeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'latitude': Required[float],
    'longitude': Required[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsSearchResponse = ModelApplemapsSearchResponseDoc
AppleMapsSearchParams = TypedDict('AppleMapsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'limit': NotRequired[int],
    'lang': NotRequired[str],
    'country': NotRequired[str],
    'filters': NotRequired[str],
    'sort': NotRequired[Literal['best_match', 'distance', 'ratings']],
}, total=False)

AppleMapsTransitDeparturesResponse = ModelApplemapsTransitDeparturesResponseDoc
AppleMapsTransitDeparturesParams = TypedDict('AppleMapsTransitDeparturesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'place_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsVenueBrowseResponse = ModelApplemapsVenueBrowseResponseDoc
AppleMapsVenueBrowseParams = TypedDict('AppleMapsVenueBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'place_id': Required[str],
    'category': NotRequired[str],
    'limit': NotRequired[int],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

class AppleMapsGroup:
    @overload
    def autocomplete(self, **params: Unpack[AppleMapsAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def autocomplete(self, **params: Unpack[AppleMapsAutocompleteTextResponseParams]) -> str: ...
    @overload
    def autocomplete(self, **params: Unpack[AppleMapsAutocompleteDefaultParams]) -> AppleMapsAutocompleteResponse: ...
    @overload
    def categories(self, **params: Unpack[AppleMapsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[AppleMapsCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[AppleMapsCategoriesDefaultParams]) -> AppleMapsCategoriesResponse: ...
    @overload
    def category_search(self, **params: Unpack[AppleMapsCategorySearchStreamParams]) -> BinaryIO: ...
    @overload
    def category_search(self, **params: Unpack[AppleMapsCategorySearchTextResponseParams]) -> str: ...
    @overload
    def category_search(self, **params: Unpack[AppleMapsCategorySearchDefaultParams]) -> AppleMapsCategorySearchResponse: ...
    @overload
    def directions(self, **params: Unpack[AppleMapsDirectionsStreamParams]) -> BinaryIO: ...
    @overload
    def directions(self, **params: Unpack[AppleMapsDirectionsTextResponseParams]) -> str: ...
    @overload
    def directions(self, **params: Unpack[AppleMapsDirectionsDefaultParams]) -> AppleMapsDirectionsResponse: ...
    @overload
    def eta(self, **params: Unpack[AppleMapsEtaStreamParams]) -> BinaryIO: ...
    @overload
    def eta(self, **params: Unpack[AppleMapsEtaTextResponseParams]) -> str: ...
    @overload
    def eta(self, **params: Unpack[AppleMapsEtaDefaultParams]) -> AppleMapsEtaResponse: ...
    @overload
    def guides(self, **params: Unpack[AppleMapsGuidesStreamParams]) -> BinaryIO: ...
    @overload
    def guides(self, **params: Unpack[AppleMapsGuidesTextResponseParams]) -> str: ...
    @overload
    def guides(self, **params: Unpack[AppleMapsGuidesDefaultParams]) -> AppleMapsGuidesResponse: ...
    @overload
    def guides_cities(self, **params: Unpack[AppleMapsGuidesCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def guides_cities(self, **params: Unpack[AppleMapsGuidesCitiesTextResponseParams]) -> str: ...
    @overload
    def guides_cities(self, **params: Unpack[AppleMapsGuidesCitiesDefaultParams]) -> AppleMapsGuidesCitiesResponse: ...
    @overload
    def guide(self, **params: Unpack[AppleMapsGuideStreamParams]) -> BinaryIO: ...
    @overload
    def guide(self, **params: Unpack[AppleMapsGuideTextResponseParams]) -> str: ...
    @overload
    def guide(self, **params: Unpack[AppleMapsGuideDefaultParams]) -> AppleMapsGuideResponse: ...
    @overload
    def guides_lookup(self, **params: Unpack[AppleMapsGuidesLookupStreamParams]) -> BinaryIO: ...
    @overload
    def guides_lookup(self, **params: Unpack[AppleMapsGuidesLookupTextResponseParams]) -> str: ...
    @overload
    def guides_lookup(self, **params: Unpack[AppleMapsGuidesLookupDefaultParams]) -> AppleMapsGuidesLookupResponse: ...
    @overload
    def guides_nearby(self, **params: Unpack[AppleMapsGuidesNearbyStreamParams]) -> BinaryIO: ...
    @overload
    def guides_nearby(self, **params: Unpack[AppleMapsGuidesNearbyTextResponseParams]) -> str: ...
    @overload
    def guides_nearby(self, **params: Unpack[AppleMapsGuidesNearbyDefaultParams]) -> AppleMapsGuidesNearbyResponse: ...
    @overload
    def guides_publisher(self, **params: Unpack[AppleMapsGuidesPublisherStreamParams]) -> BinaryIO: ...
    @overload
    def guides_publisher(self, **params: Unpack[AppleMapsGuidesPublisherTextResponseParams]) -> str: ...
    @overload
    def guides_publisher(self, **params: Unpack[AppleMapsGuidesPublisherDefaultParams]) -> AppleMapsGuidesPublisherResponse: ...
    @overload
    def guides_publishers(self, **params: Unpack[AppleMapsGuidesPublishersStreamParams]) -> BinaryIO: ...
    @overload
    def guides_publishers(self, **params: Unpack[AppleMapsGuidesPublishersTextResponseParams]) -> str: ...
    @overload
    def guides_publishers(self, **params: Unpack[AppleMapsGuidesPublishersDefaultParams]) -> AppleMapsGuidesPublishersResponse: ...
    @overload
    def place(self, **params: Unpack[AppleMapsPlaceStreamParams]) -> BinaryIO: ...
    @overload
    def place(self, **params: Unpack[AppleMapsPlaceTextResponseParams]) -> str: ...
    @overload
    def place(self, **params: Unpack[AppleMapsPlaceDefaultParams]) -> AppleMapsPlaceResponse: ...
    @overload
    def place_photos(self, **params: Unpack[AppleMapsPlacePhotosStreamParams]) -> BinaryIO: ...
    @overload
    def place_photos(self, **params: Unpack[AppleMapsPlacePhotosTextResponseParams]) -> str: ...
    @overload
    def place_photos(self, **params: Unpack[AppleMapsPlacePhotosDefaultParams]) -> AppleMapsPlacePhotosResponse: ...
    @overload
    def places(self, **params: Unpack[AppleMapsPlacesStreamParams]) -> BinaryIO: ...
    @overload
    def places(self, **params: Unpack[AppleMapsPlacesTextResponseParams]) -> str: ...
    @overload
    def places(self, **params: Unpack[AppleMapsPlacesDefaultParams]) -> AppleMapsPlacesResponse: ...
    @overload
    def reverse_geocode(self, **params: Unpack[AppleMapsReverseGeocodeStreamParams]) -> BinaryIO: ...
    @overload
    def reverse_geocode(self, **params: Unpack[AppleMapsReverseGeocodeTextResponseParams]) -> str: ...
    @overload
    def reverse_geocode(self, **params: Unpack[AppleMapsReverseGeocodeDefaultParams]) -> AppleMapsReverseGeocodeResponse: ...
    @overload
    def search(self, **params: Unpack[AppleMapsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[AppleMapsSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[AppleMapsSearchDefaultParams]) -> AppleMapsSearchResponse: ...
    @overload
    def transit_departures(self, **params: Unpack[AppleMapsTransitDeparturesStreamParams]) -> BinaryIO: ...
    @overload
    def transit_departures(self, **params: Unpack[AppleMapsTransitDeparturesTextResponseParams]) -> str: ...
    @overload
    def transit_departures(self, **params: Unpack[AppleMapsTransitDeparturesDefaultParams]) -> AppleMapsTransitDeparturesResponse: ...
    @overload
    def venue_browse(self, **params: Unpack[AppleMapsVenueBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def venue_browse(self, **params: Unpack[AppleMapsVenueBrowseTextResponseParams]) -> str: ...
    @overload
    def venue_browse(self, **params: Unpack[AppleMapsVenueBrowseDefaultParams]) -> AppleMapsVenueBrowseResponse: ...

OperationId = Literal[
    'apple-maps-autocomplete',
    'apple-maps-categories',
    'apple-maps-category-search',
    'apple-maps-directions',
    'apple-maps-eta',
    'apple-maps-guides',
    'apple-maps-guides-cities',
    'apple-maps-guide',
    'apple-maps-guides-lookup',
    'apple-maps-guides-nearby',
    'apple-maps-guides-publisher',
    'apple-maps-guides-publishers',
    'apple-maps-place',
    'apple-maps-place-photos',
    'apple-maps-places',
    'apple-maps-reverse-geocode',
    'apple-maps-search',
    'apple-maps-transit-departures',
    'apple-maps-venue-browse',
]

class CrawloraClient:
    apple_maps: AppleMapsGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-autocomplete'],
        params: AppleMapsAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsAutocompleteResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-categories'],
        params: AppleMapsCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-category-search'],
        params: AppleMapsCategorySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsCategorySearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-directions'],
        params: AppleMapsDirectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsDirectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-eta'],
        params: AppleMapsEtaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsEtaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-guides'],
        params: AppleMapsGuidesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuidesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-guides-cities'],
        params: AppleMapsGuidesCitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuidesCitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-guide'],
        params: AppleMapsGuideParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuideResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-guides-lookup'],
        params: AppleMapsGuidesLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuidesLookupResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-guides-nearby'],
        params: AppleMapsGuidesNearbyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuidesNearbyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-guides-publisher'],
        params: AppleMapsGuidesPublisherParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuidesPublisherResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-guides-publishers'],
        params: AppleMapsGuidesPublishersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuidesPublishersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-place'],
        params: AppleMapsPlaceParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsPlaceResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-place-photos'],
        params: AppleMapsPlacePhotosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsPlacePhotosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-places'],
        params: AppleMapsPlacesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsPlacesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-reverse-geocode'],
        params: AppleMapsReverseGeocodeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsReverseGeocodeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-search'],
        params: AppleMapsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-transit-departures'],
        params: AppleMapsTransitDeparturesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsTransitDeparturesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['apple-maps-venue-browse'],
        params: AppleMapsVenueBrowseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsVenueBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-autocomplete'],
        params: AppleMapsAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsAutocompleteResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-categories'],
        params: AppleMapsCategoriesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-category-search'],
        params: AppleMapsCategorySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsCategorySearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-directions'],
        params: AppleMapsDirectionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsDirectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-eta'],
        params: AppleMapsEtaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsEtaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-guides'],
        params: AppleMapsGuidesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuidesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-guides-cities'],
        params: AppleMapsGuidesCitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuidesCitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-guide'],
        params: AppleMapsGuideParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuideResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-guides-lookup'],
        params: AppleMapsGuidesLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuidesLookupResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-guides-nearby'],
        params: AppleMapsGuidesNearbyParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuidesNearbyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-guides-publisher'],
        params: AppleMapsGuidesPublisherParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuidesPublisherResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-guides-publishers'],
        params: AppleMapsGuidesPublishersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsGuidesPublishersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-place'],
        params: AppleMapsPlaceParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsPlaceResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-place-photos'],
        params: AppleMapsPlacePhotosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsPlacePhotosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-places'],
        params: AppleMapsPlacesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsPlacesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-reverse-geocode'],
        params: AppleMapsReverseGeocodeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsReverseGeocodeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-search'],
        params: AppleMapsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-transit-departures'],
        params: AppleMapsTransitDeparturesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsTransitDeparturesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['apple-maps-venue-browse'],
        params: AppleMapsVenueBrowseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> AppleMapsVenueBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class AppleMapsClient(CrawloraClient):
    def __enter__(self) -> AppleMapsClient: ...
    @overload
    def autocomplete(self, **params: Unpack[AppleMapsAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def autocomplete(self, **params: Unpack[AppleMapsAutocompleteTextResponseParams]) -> str: ...
    @overload
    def autocomplete(self, **params: Unpack[AppleMapsAutocompleteDefaultParams]) -> AppleMapsAutocompleteResponse: ...
    @overload
    def categories(self, **params: Unpack[AppleMapsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[AppleMapsCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[AppleMapsCategoriesDefaultParams]) -> AppleMapsCategoriesResponse: ...
    @overload
    def category_search(self, **params: Unpack[AppleMapsCategorySearchStreamParams]) -> BinaryIO: ...
    @overload
    def category_search(self, **params: Unpack[AppleMapsCategorySearchTextResponseParams]) -> str: ...
    @overload
    def category_search(self, **params: Unpack[AppleMapsCategorySearchDefaultParams]) -> AppleMapsCategorySearchResponse: ...
    @overload
    def directions(self, **params: Unpack[AppleMapsDirectionsStreamParams]) -> BinaryIO: ...
    @overload
    def directions(self, **params: Unpack[AppleMapsDirectionsTextResponseParams]) -> str: ...
    @overload
    def directions(self, **params: Unpack[AppleMapsDirectionsDefaultParams]) -> AppleMapsDirectionsResponse: ...
    @overload
    def eta(self, **params: Unpack[AppleMapsEtaStreamParams]) -> BinaryIO: ...
    @overload
    def eta(self, **params: Unpack[AppleMapsEtaTextResponseParams]) -> str: ...
    @overload
    def eta(self, **params: Unpack[AppleMapsEtaDefaultParams]) -> AppleMapsEtaResponse: ...
    @overload
    def guides(self, **params: Unpack[AppleMapsGuidesStreamParams]) -> BinaryIO: ...
    @overload
    def guides(self, **params: Unpack[AppleMapsGuidesTextResponseParams]) -> str: ...
    @overload
    def guides(self, **params: Unpack[AppleMapsGuidesDefaultParams]) -> AppleMapsGuidesResponse: ...
    @overload
    def guides_cities(self, **params: Unpack[AppleMapsGuidesCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def guides_cities(self, **params: Unpack[AppleMapsGuidesCitiesTextResponseParams]) -> str: ...
    @overload
    def guides_cities(self, **params: Unpack[AppleMapsGuidesCitiesDefaultParams]) -> AppleMapsGuidesCitiesResponse: ...
    @overload
    def guide(self, **params: Unpack[AppleMapsGuideStreamParams]) -> BinaryIO: ...
    @overload
    def guide(self, **params: Unpack[AppleMapsGuideTextResponseParams]) -> str: ...
    @overload
    def guide(self, **params: Unpack[AppleMapsGuideDefaultParams]) -> AppleMapsGuideResponse: ...
    @overload
    def guides_lookup(self, **params: Unpack[AppleMapsGuidesLookupStreamParams]) -> BinaryIO: ...
    @overload
    def guides_lookup(self, **params: Unpack[AppleMapsGuidesLookupTextResponseParams]) -> str: ...
    @overload
    def guides_lookup(self, **params: Unpack[AppleMapsGuidesLookupDefaultParams]) -> AppleMapsGuidesLookupResponse: ...
    @overload
    def guides_nearby(self, **params: Unpack[AppleMapsGuidesNearbyStreamParams]) -> BinaryIO: ...
    @overload
    def guides_nearby(self, **params: Unpack[AppleMapsGuidesNearbyTextResponseParams]) -> str: ...
    @overload
    def guides_nearby(self, **params: Unpack[AppleMapsGuidesNearbyDefaultParams]) -> AppleMapsGuidesNearbyResponse: ...
    @overload
    def guides_publisher(self, **params: Unpack[AppleMapsGuidesPublisherStreamParams]) -> BinaryIO: ...
    @overload
    def guides_publisher(self, **params: Unpack[AppleMapsGuidesPublisherTextResponseParams]) -> str: ...
    @overload
    def guides_publisher(self, **params: Unpack[AppleMapsGuidesPublisherDefaultParams]) -> AppleMapsGuidesPublisherResponse: ...
    @overload
    def guides_publishers(self, **params: Unpack[AppleMapsGuidesPublishersStreamParams]) -> BinaryIO: ...
    @overload
    def guides_publishers(self, **params: Unpack[AppleMapsGuidesPublishersTextResponseParams]) -> str: ...
    @overload
    def guides_publishers(self, **params: Unpack[AppleMapsGuidesPublishersDefaultParams]) -> AppleMapsGuidesPublishersResponse: ...
    @overload
    def place(self, **params: Unpack[AppleMapsPlaceStreamParams]) -> BinaryIO: ...
    @overload
    def place(self, **params: Unpack[AppleMapsPlaceTextResponseParams]) -> str: ...
    @overload
    def place(self, **params: Unpack[AppleMapsPlaceDefaultParams]) -> AppleMapsPlaceResponse: ...
    @overload
    def place_photos(self, **params: Unpack[AppleMapsPlacePhotosStreamParams]) -> BinaryIO: ...
    @overload
    def place_photos(self, **params: Unpack[AppleMapsPlacePhotosTextResponseParams]) -> str: ...
    @overload
    def place_photos(self, **params: Unpack[AppleMapsPlacePhotosDefaultParams]) -> AppleMapsPlacePhotosResponse: ...
    @overload
    def places(self, **params: Unpack[AppleMapsPlacesStreamParams]) -> BinaryIO: ...
    @overload
    def places(self, **params: Unpack[AppleMapsPlacesTextResponseParams]) -> str: ...
    @overload
    def places(self, **params: Unpack[AppleMapsPlacesDefaultParams]) -> AppleMapsPlacesResponse: ...
    @overload
    def reverse_geocode(self, **params: Unpack[AppleMapsReverseGeocodeStreamParams]) -> BinaryIO: ...
    @overload
    def reverse_geocode(self, **params: Unpack[AppleMapsReverseGeocodeTextResponseParams]) -> str: ...
    @overload
    def reverse_geocode(self, **params: Unpack[AppleMapsReverseGeocodeDefaultParams]) -> AppleMapsReverseGeocodeResponse: ...
    @overload
    def search(self, **params: Unpack[AppleMapsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[AppleMapsSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[AppleMapsSearchDefaultParams]) -> AppleMapsSearchResponse: ...
    @overload
    def transit_departures(self, **params: Unpack[AppleMapsTransitDeparturesStreamParams]) -> BinaryIO: ...
    @overload
    def transit_departures(self, **params: Unpack[AppleMapsTransitDeparturesTextResponseParams]) -> str: ...
    @overload
    def transit_departures(self, **params: Unpack[AppleMapsTransitDeparturesDefaultParams]) -> AppleMapsTransitDeparturesResponse: ...
    @overload
    def venue_browse(self, **params: Unpack[AppleMapsVenueBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def venue_browse(self, **params: Unpack[AppleMapsVenueBrowseTextResponseParams]) -> str: ...
    @overload
    def venue_browse(self, **params: Unpack[AppleMapsVenueBrowseDefaultParams]) -> AppleMapsVenueBrowseResponse: ...

class AsyncAppleMapsClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncAppleMapsClient: ...
    apple_maps: _AsyncAppleMapsGroup
    @overload
    async def autocomplete(self, **params: Unpack[AppleMapsAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def autocomplete(self, **params: Unpack[AppleMapsAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def autocomplete(self, **params: Unpack[AppleMapsAutocompleteDefaultParams]) -> AppleMapsAutocompleteResponse: ...
    @overload
    async def categories(self, **params: Unpack[AppleMapsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[AppleMapsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[AppleMapsCategoriesDefaultParams]) -> AppleMapsCategoriesResponse: ...
    @overload
    async def category_search(self, **params: Unpack[AppleMapsCategorySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def category_search(self, **params: Unpack[AppleMapsCategorySearchTextResponseParams]) -> str: ...
    @overload
    async def category_search(self, **params: Unpack[AppleMapsCategorySearchDefaultParams]) -> AppleMapsCategorySearchResponse: ...
    @overload
    async def directions(self, **params: Unpack[AppleMapsDirectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def directions(self, **params: Unpack[AppleMapsDirectionsTextResponseParams]) -> str: ...
    @overload
    async def directions(self, **params: Unpack[AppleMapsDirectionsDefaultParams]) -> AppleMapsDirectionsResponse: ...
    @overload
    async def eta(self, **params: Unpack[AppleMapsEtaStreamParams]) -> BinaryIO: ...
    @overload
    async def eta(self, **params: Unpack[AppleMapsEtaTextResponseParams]) -> str: ...
    @overload
    async def eta(self, **params: Unpack[AppleMapsEtaDefaultParams]) -> AppleMapsEtaResponse: ...
    @overload
    async def guides(self, **params: Unpack[AppleMapsGuidesStreamParams]) -> BinaryIO: ...
    @overload
    async def guides(self, **params: Unpack[AppleMapsGuidesTextResponseParams]) -> str: ...
    @overload
    async def guides(self, **params: Unpack[AppleMapsGuidesDefaultParams]) -> AppleMapsGuidesResponse: ...
    @overload
    async def guides_cities(self, **params: Unpack[AppleMapsGuidesCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_cities(self, **params: Unpack[AppleMapsGuidesCitiesTextResponseParams]) -> str: ...
    @overload
    async def guides_cities(self, **params: Unpack[AppleMapsGuidesCitiesDefaultParams]) -> AppleMapsGuidesCitiesResponse: ...
    @overload
    async def guide(self, **params: Unpack[AppleMapsGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def guide(self, **params: Unpack[AppleMapsGuideTextResponseParams]) -> str: ...
    @overload
    async def guide(self, **params: Unpack[AppleMapsGuideDefaultParams]) -> AppleMapsGuideResponse: ...
    @overload
    async def guides_lookup(self, **params: Unpack[AppleMapsGuidesLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_lookup(self, **params: Unpack[AppleMapsGuidesLookupTextResponseParams]) -> str: ...
    @overload
    async def guides_lookup(self, **params: Unpack[AppleMapsGuidesLookupDefaultParams]) -> AppleMapsGuidesLookupResponse: ...
    @overload
    async def guides_nearby(self, **params: Unpack[AppleMapsGuidesNearbyStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_nearby(self, **params: Unpack[AppleMapsGuidesNearbyTextResponseParams]) -> str: ...
    @overload
    async def guides_nearby(self, **params: Unpack[AppleMapsGuidesNearbyDefaultParams]) -> AppleMapsGuidesNearbyResponse: ...
    @overload
    async def guides_publisher(self, **params: Unpack[AppleMapsGuidesPublisherStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_publisher(self, **params: Unpack[AppleMapsGuidesPublisherTextResponseParams]) -> str: ...
    @overload
    async def guides_publisher(self, **params: Unpack[AppleMapsGuidesPublisherDefaultParams]) -> AppleMapsGuidesPublisherResponse: ...
    @overload
    async def guides_publishers(self, **params: Unpack[AppleMapsGuidesPublishersStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_publishers(self, **params: Unpack[AppleMapsGuidesPublishersTextResponseParams]) -> str: ...
    @overload
    async def guides_publishers(self, **params: Unpack[AppleMapsGuidesPublishersDefaultParams]) -> AppleMapsGuidesPublishersResponse: ...
    @overload
    async def place(self, **params: Unpack[AppleMapsPlaceStreamParams]) -> BinaryIO: ...
    @overload
    async def place(self, **params: Unpack[AppleMapsPlaceTextResponseParams]) -> str: ...
    @overload
    async def place(self, **params: Unpack[AppleMapsPlaceDefaultParams]) -> AppleMapsPlaceResponse: ...
    @overload
    async def place_photos(self, **params: Unpack[AppleMapsPlacePhotosStreamParams]) -> BinaryIO: ...
    @overload
    async def place_photos(self, **params: Unpack[AppleMapsPlacePhotosTextResponseParams]) -> str: ...
    @overload
    async def place_photos(self, **params: Unpack[AppleMapsPlacePhotosDefaultParams]) -> AppleMapsPlacePhotosResponse: ...
    @overload
    async def places(self, **params: Unpack[AppleMapsPlacesStreamParams]) -> BinaryIO: ...
    @overload
    async def places(self, **params: Unpack[AppleMapsPlacesTextResponseParams]) -> str: ...
    @overload
    async def places(self, **params: Unpack[AppleMapsPlacesDefaultParams]) -> AppleMapsPlacesResponse: ...
    @overload
    async def reverse_geocode(self, **params: Unpack[AppleMapsReverseGeocodeStreamParams]) -> BinaryIO: ...
    @overload
    async def reverse_geocode(self, **params: Unpack[AppleMapsReverseGeocodeTextResponseParams]) -> str: ...
    @overload
    async def reverse_geocode(self, **params: Unpack[AppleMapsReverseGeocodeDefaultParams]) -> AppleMapsReverseGeocodeResponse: ...
    @overload
    async def search(self, **params: Unpack[AppleMapsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[AppleMapsSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[AppleMapsSearchDefaultParams]) -> AppleMapsSearchResponse: ...
    @overload
    async def transit_departures(self, **params: Unpack[AppleMapsTransitDeparturesStreamParams]) -> BinaryIO: ...
    @overload
    async def transit_departures(self, **params: Unpack[AppleMapsTransitDeparturesTextResponseParams]) -> str: ...
    @overload
    async def transit_departures(self, **params: Unpack[AppleMapsTransitDeparturesDefaultParams]) -> AppleMapsTransitDeparturesResponse: ...
    @overload
    async def venue_browse(self, **params: Unpack[AppleMapsVenueBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_browse(self, **params: Unpack[AppleMapsVenueBrowseTextResponseParams]) -> str: ...
    @overload
    async def venue_browse(self, **params: Unpack[AppleMapsVenueBrowseDefaultParams]) -> AppleMapsVenueBrowseResponse: ...

class _AsyncAppleMapsGroup:
    @overload
    async def autocomplete(self, **params: Unpack[AppleMapsAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def autocomplete(self, **params: Unpack[AppleMapsAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def autocomplete(self, **params: Unpack[AppleMapsAutocompleteDefaultParams]) -> AppleMapsAutocompleteResponse: ...
    @overload
    async def categories(self, **params: Unpack[AppleMapsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[AppleMapsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[AppleMapsCategoriesDefaultParams]) -> AppleMapsCategoriesResponse: ...
    @overload
    async def category_search(self, **params: Unpack[AppleMapsCategorySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def category_search(self, **params: Unpack[AppleMapsCategorySearchTextResponseParams]) -> str: ...
    @overload
    async def category_search(self, **params: Unpack[AppleMapsCategorySearchDefaultParams]) -> AppleMapsCategorySearchResponse: ...
    @overload
    async def directions(self, **params: Unpack[AppleMapsDirectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def directions(self, **params: Unpack[AppleMapsDirectionsTextResponseParams]) -> str: ...
    @overload
    async def directions(self, **params: Unpack[AppleMapsDirectionsDefaultParams]) -> AppleMapsDirectionsResponse: ...
    @overload
    async def eta(self, **params: Unpack[AppleMapsEtaStreamParams]) -> BinaryIO: ...
    @overload
    async def eta(self, **params: Unpack[AppleMapsEtaTextResponseParams]) -> str: ...
    @overload
    async def eta(self, **params: Unpack[AppleMapsEtaDefaultParams]) -> AppleMapsEtaResponse: ...
    @overload
    async def guides(self, **params: Unpack[AppleMapsGuidesStreamParams]) -> BinaryIO: ...
    @overload
    async def guides(self, **params: Unpack[AppleMapsGuidesTextResponseParams]) -> str: ...
    @overload
    async def guides(self, **params: Unpack[AppleMapsGuidesDefaultParams]) -> AppleMapsGuidesResponse: ...
    @overload
    async def guides_cities(self, **params: Unpack[AppleMapsGuidesCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_cities(self, **params: Unpack[AppleMapsGuidesCitiesTextResponseParams]) -> str: ...
    @overload
    async def guides_cities(self, **params: Unpack[AppleMapsGuidesCitiesDefaultParams]) -> AppleMapsGuidesCitiesResponse: ...
    @overload
    async def guide(self, **params: Unpack[AppleMapsGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def guide(self, **params: Unpack[AppleMapsGuideTextResponseParams]) -> str: ...
    @overload
    async def guide(self, **params: Unpack[AppleMapsGuideDefaultParams]) -> AppleMapsGuideResponse: ...
    @overload
    async def guides_lookup(self, **params: Unpack[AppleMapsGuidesLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_lookup(self, **params: Unpack[AppleMapsGuidesLookupTextResponseParams]) -> str: ...
    @overload
    async def guides_lookup(self, **params: Unpack[AppleMapsGuidesLookupDefaultParams]) -> AppleMapsGuidesLookupResponse: ...
    @overload
    async def guides_nearby(self, **params: Unpack[AppleMapsGuidesNearbyStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_nearby(self, **params: Unpack[AppleMapsGuidesNearbyTextResponseParams]) -> str: ...
    @overload
    async def guides_nearby(self, **params: Unpack[AppleMapsGuidesNearbyDefaultParams]) -> AppleMapsGuidesNearbyResponse: ...
    @overload
    async def guides_publisher(self, **params: Unpack[AppleMapsGuidesPublisherStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_publisher(self, **params: Unpack[AppleMapsGuidesPublisherTextResponseParams]) -> str: ...
    @overload
    async def guides_publisher(self, **params: Unpack[AppleMapsGuidesPublisherDefaultParams]) -> AppleMapsGuidesPublisherResponse: ...
    @overload
    async def guides_publishers(self, **params: Unpack[AppleMapsGuidesPublishersStreamParams]) -> BinaryIO: ...
    @overload
    async def guides_publishers(self, **params: Unpack[AppleMapsGuidesPublishersTextResponseParams]) -> str: ...
    @overload
    async def guides_publishers(self, **params: Unpack[AppleMapsGuidesPublishersDefaultParams]) -> AppleMapsGuidesPublishersResponse: ...
    @overload
    async def place(self, **params: Unpack[AppleMapsPlaceStreamParams]) -> BinaryIO: ...
    @overload
    async def place(self, **params: Unpack[AppleMapsPlaceTextResponseParams]) -> str: ...
    @overload
    async def place(self, **params: Unpack[AppleMapsPlaceDefaultParams]) -> AppleMapsPlaceResponse: ...
    @overload
    async def place_photos(self, **params: Unpack[AppleMapsPlacePhotosStreamParams]) -> BinaryIO: ...
    @overload
    async def place_photos(self, **params: Unpack[AppleMapsPlacePhotosTextResponseParams]) -> str: ...
    @overload
    async def place_photos(self, **params: Unpack[AppleMapsPlacePhotosDefaultParams]) -> AppleMapsPlacePhotosResponse: ...
    @overload
    async def places(self, **params: Unpack[AppleMapsPlacesStreamParams]) -> BinaryIO: ...
    @overload
    async def places(self, **params: Unpack[AppleMapsPlacesTextResponseParams]) -> str: ...
    @overload
    async def places(self, **params: Unpack[AppleMapsPlacesDefaultParams]) -> AppleMapsPlacesResponse: ...
    @overload
    async def reverse_geocode(self, **params: Unpack[AppleMapsReverseGeocodeStreamParams]) -> BinaryIO: ...
    @overload
    async def reverse_geocode(self, **params: Unpack[AppleMapsReverseGeocodeTextResponseParams]) -> str: ...
    @overload
    async def reverse_geocode(self, **params: Unpack[AppleMapsReverseGeocodeDefaultParams]) -> AppleMapsReverseGeocodeResponse: ...
    @overload
    async def search(self, **params: Unpack[AppleMapsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[AppleMapsSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[AppleMapsSearchDefaultParams]) -> AppleMapsSearchResponse: ...
    @overload
    async def transit_departures(self, **params: Unpack[AppleMapsTransitDeparturesStreamParams]) -> BinaryIO: ...
    @overload
    async def transit_departures(self, **params: Unpack[AppleMapsTransitDeparturesTextResponseParams]) -> str: ...
    @overload
    async def transit_departures(self, **params: Unpack[AppleMapsTransitDeparturesDefaultParams]) -> AppleMapsTransitDeparturesResponse: ...
    @overload
    async def venue_browse(self, **params: Unpack[AppleMapsVenueBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def venue_browse(self, **params: Unpack[AppleMapsVenueBrowseTextResponseParams]) -> str: ...
    @overload
    async def venue_browse(self, **params: Unpack[AppleMapsVenueBrowseDefaultParams]) -> AppleMapsVenueBrowseResponse: ...

AppleMapsAutocompleteDefaultParams = TypedDict('AppleMapsAutocompleteDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsAutocompleteTextResponseParams = TypedDict('AppleMapsAutocompleteTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsAutocompleteStreamParams = TypedDict('AppleMapsAutocompleteStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsCategoriesDefaultParams = TypedDict('AppleMapsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsCategoriesTextResponseParams = TypedDict('AppleMapsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsCategoriesStreamParams = TypedDict('AppleMapsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsCategorySearchDefaultParams = TypedDict('AppleMapsCategorySearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[str],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'limit': NotRequired[int],
    'lang': NotRequired[str],
    'country': NotRequired[str],
    'filters': NotRequired[str],
    'sort': NotRequired[Literal['best_match', 'distance', 'ratings']],
}, total=False)

AppleMapsCategorySearchTextResponseParams = TypedDict('AppleMapsCategorySearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[str],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'limit': NotRequired[int],
    'lang': NotRequired[str],
    'country': NotRequired[str],
    'filters': NotRequired[str],
    'sort': NotRequired[Literal['best_match', 'distance', 'ratings']],
}, total=False)

AppleMapsCategorySearchStreamParams = TypedDict('AppleMapsCategorySearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[str],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'limit': NotRequired[int],
    'lang': NotRequired[str],
    'country': NotRequired[str],
    'filters': NotRequired[str],
    'sort': NotRequired[Literal['best_match', 'distance', 'ratings']],
}, total=False)

AppleMapsDirectionsDefaultParams = TypedDict('AppleMapsDirectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'origin_latitude': Required[float],
    'origin_longitude': Required[float],
    'destination_latitude': Required[float],
    'destination_longitude': Required[float],
    'via': NotRequired[str],
    'mode': NotRequired[Literal['driving', 'walking', 'cycling']],
    'avoid_tolls': NotRequired[bool],
    'avoid_highways': NotRequired[bool],
    'avoid_stairs': NotRequired[bool],
    'depart_at': NotRequired[str],
    'detail': NotRequired[Literal['summary', 'steps', 'full']],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsDirectionsTextResponseParams = TypedDict('AppleMapsDirectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'origin_latitude': Required[float],
    'origin_longitude': Required[float],
    'destination_latitude': Required[float],
    'destination_longitude': Required[float],
    'via': NotRequired[str],
    'mode': NotRequired[Literal['driving', 'walking', 'cycling']],
    'avoid_tolls': NotRequired[bool],
    'avoid_highways': NotRequired[bool],
    'avoid_stairs': NotRequired[bool],
    'depart_at': NotRequired[str],
    'detail': NotRequired[Literal['summary', 'steps', 'full']],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsDirectionsStreamParams = TypedDict('AppleMapsDirectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'origin_latitude': Required[float],
    'origin_longitude': Required[float],
    'destination_latitude': Required[float],
    'destination_longitude': Required[float],
    'via': NotRequired[str],
    'mode': NotRequired[Literal['driving', 'walking', 'cycling']],
    'avoid_tolls': NotRequired[bool],
    'avoid_highways': NotRequired[bool],
    'avoid_stairs': NotRequired[bool],
    'depart_at': NotRequired[str],
    'detail': NotRequired[Literal['summary', 'steps', 'full']],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsEtaDefaultParams = TypedDict('AppleMapsEtaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'origin_latitude': Required[float],
    'origin_longitude': Required[float],
    'destination_latitude': Required[float],
    'destination_longitude': Required[float],
    'mode': NotRequired[Literal['driving', 'walking']],
    'country': NotRequired[str],
}, total=False)

AppleMapsEtaTextResponseParams = TypedDict('AppleMapsEtaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'origin_latitude': Required[float],
    'origin_longitude': Required[float],
    'destination_latitude': Required[float],
    'destination_longitude': Required[float],
    'mode': NotRequired[Literal['driving', 'walking']],
    'country': NotRequired[str],
}, total=False)

AppleMapsEtaStreamParams = TypedDict('AppleMapsEtaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'origin_latitude': Required[float],
    'origin_longitude': Required[float],
    'destination_latitude': Required[float],
    'destination_longitude': Required[float],
    'mode': NotRequired[Literal['driving', 'walking']],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesDefaultParams = TypedDict('AppleMapsGuidesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_id': NotRequired[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesTextResponseParams = TypedDict('AppleMapsGuidesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_id': NotRequired[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesStreamParams = TypedDict('AppleMapsGuidesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_id': NotRequired[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesCitiesDefaultParams = TypedDict('AppleMapsGuidesCitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesCitiesTextResponseParams = TypedDict('AppleMapsGuidesCitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesCitiesStreamParams = TypedDict('AppleMapsGuidesCitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuideDefaultParams = TypedDict('AppleMapsGuideDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'guide_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuideTextResponseParams = TypedDict('AppleMapsGuideTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'guide_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuideStreamParams = TypedDict('AppleMapsGuideStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'guide_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesLookupDefaultParams = TypedDict('AppleMapsGuidesLookupDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'guide_ids': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesLookupTextResponseParams = TypedDict('AppleMapsGuidesLookupTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'guide_ids': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesLookupStreamParams = TypedDict('AppleMapsGuidesLookupStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'guide_ids': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesNearbyDefaultParams = TypedDict('AppleMapsGuidesNearbyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesNearbyTextResponseParams = TypedDict('AppleMapsGuidesNearbyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesNearbyStreamParams = TypedDict('AppleMapsGuidesNearbyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesPublisherDefaultParams = TypedDict('AppleMapsGuidesPublisherDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'publisher_id': Required[str],
    'city_id': NotRequired[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesPublisherTextResponseParams = TypedDict('AppleMapsGuidesPublisherTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'publisher_id': Required[str],
    'city_id': NotRequired[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesPublisherStreamParams = TypedDict('AppleMapsGuidesPublisherStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'publisher_id': Required[str],
    'city_id': NotRequired[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesPublishersDefaultParams = TypedDict('AppleMapsGuidesPublishersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_id': NotRequired[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesPublishersTextResponseParams = TypedDict('AppleMapsGuidesPublishersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_id': NotRequired[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsGuidesPublishersStreamParams = TypedDict('AppleMapsGuidesPublishersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_id': NotRequired[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsPlaceDefaultParams = TypedDict('AppleMapsPlaceDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'place_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsPlaceTextResponseParams = TypedDict('AppleMapsPlaceTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'place_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsPlaceStreamParams = TypedDict('AppleMapsPlaceStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'place_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsPlacePhotosDefaultParams = TypedDict('AppleMapsPlacePhotosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'place_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsPlacePhotosTextResponseParams = TypedDict('AppleMapsPlacePhotosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'place_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsPlacePhotosStreamParams = TypedDict('AppleMapsPlacePhotosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'place_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsPlacesDefaultParams = TypedDict('AppleMapsPlacesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'place_ids': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsPlacesTextResponseParams = TypedDict('AppleMapsPlacesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'place_ids': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsPlacesStreamParams = TypedDict('AppleMapsPlacesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'place_ids': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsReverseGeocodeDefaultParams = TypedDict('AppleMapsReverseGeocodeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'latitude': Required[float],
    'longitude': Required[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsReverseGeocodeTextResponseParams = TypedDict('AppleMapsReverseGeocodeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'latitude': Required[float],
    'longitude': Required[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsReverseGeocodeStreamParams = TypedDict('AppleMapsReverseGeocodeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'latitude': Required[float],
    'longitude': Required[float],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsSearchDefaultParams = TypedDict('AppleMapsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'limit': NotRequired[int],
    'lang': NotRequired[str],
    'country': NotRequired[str],
    'filters': NotRequired[str],
    'sort': NotRequired[Literal['best_match', 'distance', 'ratings']],
}, total=False)

AppleMapsSearchTextResponseParams = TypedDict('AppleMapsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'limit': NotRequired[int],
    'lang': NotRequired[str],
    'country': NotRequired[str],
    'filters': NotRequired[str],
    'sort': NotRequired[Literal['best_match', 'distance', 'ratings']],
}, total=False)

AppleMapsSearchStreamParams = TypedDict('AppleMapsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'latitude': Required[float],
    'longitude': Required[float],
    'span': NotRequired[float],
    'limit': NotRequired[int],
    'lang': NotRequired[str],
    'country': NotRequired[str],
    'filters': NotRequired[str],
    'sort': NotRequired[Literal['best_match', 'distance', 'ratings']],
}, total=False)

AppleMapsTransitDeparturesDefaultParams = TypedDict('AppleMapsTransitDeparturesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'place_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsTransitDeparturesTextResponseParams = TypedDict('AppleMapsTransitDeparturesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'place_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsTransitDeparturesStreamParams = TypedDict('AppleMapsTransitDeparturesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'place_id': Required[str],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsVenueBrowseDefaultParams = TypedDict('AppleMapsVenueBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'place_id': Required[str],
    'category': NotRequired[str],
    'limit': NotRequired[int],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsVenueBrowseTextResponseParams = TypedDict('AppleMapsVenueBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'place_id': Required[str],
    'category': NotRequired[str],
    'limit': NotRequired[int],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)

AppleMapsVenueBrowseStreamParams = TypedDict('AppleMapsVenueBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'place_id': Required[str],
    'category': NotRequired[str],
    'limit': NotRequired[int],
    'lang': NotRequired[str],
    'country': NotRequired[str],
}, total=False)
