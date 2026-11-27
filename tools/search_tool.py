
from ddgs import DDGS


SEARCH_GROUPS = [
    [
        "artificial intelligence market",
        "AI market forecast",
        "global AI market growth",
    ],
    [
        "Stanford AI Index 2026",
        "AI industry investment trends",
    ],
    [
        "leading generative AI companies",
        "AI market leaders",
    ],
    [
        "EU AI Act",
        "European Commission AI regulation",
        "AI risks and governance",
    ],
]


def collect_search_results():
    sections = []

    for group_number, queries in enumerate(SEARCH_GROUPS, start=1):
        print(f"\nSearching research category {group_number}...")
        category_results = []

        for query in queries:
            try:
                results = list(DDGS().text(query, max_results=4))

                if results:
                    category_results = results
                    print(f"Found {len(results)} results.")
                    break

            except Exception as error:
                print(f"Search attempt failed: {error}")

        if not category_results:
            sections.append(
                f"CATEGORY {group_number}\n"
                "No usable results found."
            )
            continue

        formatted = [f"CATEGORY {group_number}"]

        for index, result in enumerate(category_results, start=1):
            formatted.append(
                f"Result {index}\n"
                f"Title: {result.get('title', 'N/A')}\n"
                f"URL: {result.get('href', 'N/A')}\n"
                f"Description: {result.get('body', 'N/A')}"
            )

        sections.append("\n".join(formatted))

    search_context = "\n\n".join(sections)

    if not any("Title:" in section for section in sections):
        raise RuntimeError("No usable search results were collected.")

    return search_context
