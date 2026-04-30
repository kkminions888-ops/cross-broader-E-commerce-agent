import json
from urllib import error, parse, request


class SerpAPISearchProvider:
    def __init__(self, api_key: str, engine: str = "google") -> None:
        self.api_key = api_key
        self.engine = engine

    def search(self, queries: list[str]) -> list[dict[str, str]]:
        results: list[dict[str, str]] = []
        for query in queries:
            params = parse.urlencode(
                {
                    "engine": self.engine,
                    "q": query,
                    "api_key": self.api_key,
                }
            )
            url = f"https://serpapi.com/search.json?{params}"
            try:
                with request.urlopen(url, timeout=30) as response:
                    raw_payload = response.read().decode("utf-8")
            except error.URLError as exc:
                raise RuntimeError(f"SerpAPI request failed: {exc}") from exc

            payload = json.loads(raw_payload)
            organic_results = payload.get("organic_results", [])
            for item in organic_results[:3]:
                results.append(
                    {
                        "title": str(item.get("title", "")),
                        "url": str(item.get("link", "")),
                        "snippet": str(item.get("snippet", "")),
                    }
                )
        return results
