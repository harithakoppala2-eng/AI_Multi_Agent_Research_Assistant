from ddgs import DDGS


def research_agent(topic):
    print("Research Agent started...")
    print(f"Research Topic: {topic}")

    backends = ["duckduckgo", "bing", "brave"]

    for backend in backends:
        try:
            print(f"Searching using {backend}...")

            results = DDGS(timeout=20).text(
                topic,
                max_results=5,
                backend=backend
            )

            research_data = []

            for index, result in enumerate(results, 1):
                research_data.append({
                    "id": index,
                    "title": result.get("title", ""),
                    "url": result.get("href", ""),
                    "content": result.get("body", "")
                })

            if research_data:
                print("Research completed successfully!")
                return research_data

        except Exception as e:
            print(f"{backend} search failed: {e}")
            print("Trying another search provider...")

    print("All search providers failed.")
    return []


if __name__ == "__main__":
    topic = input("Enter research topic: ")

    results = research_agent(topic)

    if results:
        for result in results:
            print("\n" + "=" * 50)
            print("Title:", result["title"])
            print("URL:", result["url"])
            print("Content:", result["content"])
    else:
        print("No research results found.")