"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class AppleMapsClient(CrawloraClient):
    """Synchronous Apple Maps API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-apple-maps-python/0.1.0')
        super().__init__(*args, **kwargs)

    def autocomplete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-autocomplete', params, response_type=response_type, timeout=timeout, headers=headers)

    def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def category_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-category-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def directions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-directions', params, response_type=response_type, timeout=timeout, headers=headers)

    def eta(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-eta', params, response_type=response_type, timeout=timeout, headers=headers)

    def guides(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-guides', params, response_type=response_type, timeout=timeout, headers=headers)

    def guides_cities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-guides-cities', params, response_type=response_type, timeout=timeout, headers=headers)

    def guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    def guides_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-guides-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    def guides_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-guides-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    def guides_publisher(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-guides-publisher', params, response_type=response_type, timeout=timeout, headers=headers)

    def guides_publishers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-guides-publishers', params, response_type=response_type, timeout=timeout, headers=headers)

    def place(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-place', params, response_type=response_type, timeout=timeout, headers=headers)

    def place_photos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-place-photos', params, response_type=response_type, timeout=timeout, headers=headers)

    def places(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-places', params, response_type=response_type, timeout=timeout, headers=headers)

    def reverse_geocode(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-reverse-geocode', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def transit_departures(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-transit-departures', params, response_type=response_type, timeout=timeout, headers=headers)

    def venue_browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('apple-maps-venue-browse', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncAppleMapsClient(AsyncCrawloraClient):
    """Asynchronous Apple Maps API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-apple-maps-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def autocomplete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-autocomplete', params, response_type=response_type, timeout=timeout, headers=headers)

    async def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def category_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-category-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def directions(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-directions', params, response_type=response_type, timeout=timeout, headers=headers)

    async def eta(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-eta', params, response_type=response_type, timeout=timeout, headers=headers)

    async def guides(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-guides', params, response_type=response_type, timeout=timeout, headers=headers)

    async def guides_cities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-guides-cities', params, response_type=response_type, timeout=timeout, headers=headers)

    async def guide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-guide', params, response_type=response_type, timeout=timeout, headers=headers)

    async def guides_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-guides-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    async def guides_nearby(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-guides-nearby', params, response_type=response_type, timeout=timeout, headers=headers)

    async def guides_publisher(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-guides-publisher', params, response_type=response_type, timeout=timeout, headers=headers)

    async def guides_publishers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-guides-publishers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def place(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-place', params, response_type=response_type, timeout=timeout, headers=headers)

    async def place_photos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-place-photos', params, response_type=response_type, timeout=timeout, headers=headers)

    async def places(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-places', params, response_type=response_type, timeout=timeout, headers=headers)

    async def reverse_geocode(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-reverse-geocode', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def transit_departures(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-transit-departures', params, response_type=response_type, timeout=timeout, headers=headers)

    async def venue_browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('apple-maps-venue-browse', params, response_type=response_type, timeout=timeout, headers=headers)
