from tools.tools import scrape_url, search
from pipeline.pipeline import run_research_pipeline
# results = search.invoke("latest advancements in AI research")

# scraped_content = scrape_url.invoke("https://nyvoraai.github.io/ai-news/ai-research-this-week.html")

# print("Search Results:", results)

# print("Scraped Content:", scraped_content)

result = run_research_pipeline("latest advancements in AI research")


