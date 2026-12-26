
import os
from typing import Optional, List
from urllib.parse import urlsplit, urlunsplit

from dotenv import load_dotenv
from tavily import TavilyClient


# Load API keys
load_dotenv(dotenv_path=".env", override=True)

tavily_api_key = os.getenv("TAVILY_API_KEY")

if not tavily_api_key:
    raise ValueError("TAVILY_API_KEY not found in .env file")


# Connect to Tavily
tavily_client = TavilyClient(api_key=tavily_api_key)


def normalize_url(url: str) -> str:
    """
    Normalize URLs for duplicate detection.

    - Converts scheme and hostname to lowercase.
    - Removes URL fragments.
    - Removes trailing slashes from paths.
    - Preserves query parameters.
    - Does not modify the original URL stored in results.
    """
    if not url:
        return ""

    try:
        parsed = urlsplit(url.strip())

        scheme = parsed.scheme.lower()
        netloc = parsed.netloc.lower()
        path = parsed.path.rstrip("/")

        return urlunsplit((
            scheme,
            netloc,
            path,
            parsed.query,
            ""
        ))

    except ValueError:
        return url.strip()


def remove_duplicate_sources(results: list):
    """
    Remove duplicate sources based on normalized URLs.

    Preserve the original source information and combine
    search queries that discovered the same source.
    """
    unique_results = {}
    duplicates_removed = 0

    for result in results:

        original_url = result.get("url") or ""

        if not original_url:
            # Keep results without URLs rather than accidentally
            # merging unrelated sources.
            unique_results[f"missing_url_{len(unique_results)}"] = result
            continue

        normalized = normalize_url(original_url)

        if normalized not in unique_results:

            result["search_queries"] = [
                result.get("search_query", "")
            ]

            result["duplicate_count"] = 0

            unique_results[normalized] = result

        else:
            existing = unique_results[normalized]

            search_query = result.get("search_query", "")

            if (
                search_query
                and search_query not in existing["search_queries"]
            ):
                existing["search_queries"].append(search_query)

            existing["duplicate_count"] += 1
            duplicates_removed += 1

    return list(unique_results.values()), duplicates_removed


def search_web(
    query: str = "",
    queries: Optional[List[str]] = None
):
    """
    Search the web using one or multiple research queries.
    Remove duplicate URLs before returning the results.
    """

    search_queries = queries if queries else [query]

    all_results = []

    for search_query in search_queries[:2]:

        if not search_query.strip():
            continue

        response = tavily_client.search(
            query=search_query,
            search_depth="basic",
            max_results=5
        )

        for result in response.get("results", []):

            all_results.append({
                "search_query": search_query,
                "title": result.get("title"),
                "url": result.get("url"),
                "content": result.get("content"),
                "score": result.get("score")
            })

    # Remove duplicate sources
    unique_results, duplicates_removed = remove_duplicate_sources(
        all_results
    )

    return {
        "results": unique_results,
        "duplicates_removed": duplicates_removed,
        "total_results": len(all_results),
        "unique_results": len(unique_results)
    }


# Test the search function independently
if __name__ == "__main__":

    # Test duplicate URL detection
    print("\n===== DUPLICATE DETECTION TEST =====")

    sample_results = [
        {
            "search_query": "Query 1",
            "title": "AI in Education",
            "url": "https://example.com/ai-education",
            "content": "Sample content",
            "score": 0.9
        },
        {
            "search_query": "Query 2",
            "title": "AI in Education",
            "url": "https://example.com/ai-education/",
            "content": "Duplicate content",
            "score": 0.8
        },
        {
            "search_query": "Query 2",
            "title": "AI in Employment",
            "url": "https://example.com/ai-employment",
            "content": "Different content",
            "score": 0.7
        }
    ]

    unique, duplicates = remove_duplicate_sources(sample_results)

    print("Original sources:", len(sample_results))
    print("Unique sources:", len(unique))
    print("Duplicates removed:", duplicates)

    for source in unique:
        print("\nTitle:", source["title"])
        print("URL:", source["url"])
        print("Duplicate count:", source["duplicate_count"])
        print("Discovered through:", source["search_queries"])


    print("\n===== INTELLSCOPE WEB SEARCH =====")

    results = search_web(
        query="Impact of Artificial Intelligence on employment in India"
    )

    print("\nTotal sources retrieved:", results["total_results"])
    print("Unique sources:", results["unique_results"])
    print("Duplicates removed:", results["duplicates_removed"])

    for index, result in enumerate(results["results"], start=1):

        print(f"\nSOURCE {index}")
        print("Title:", result["title"])
        print("URL:", result["url"])
        print("Search queries:", result["search_queries"])
        print("Duplicate count:", result["duplicate_count"])
        print("Content:", result["content"])
    