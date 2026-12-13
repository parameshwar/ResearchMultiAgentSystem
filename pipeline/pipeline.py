from agents.agents import search_agent, scraping_agent, writer_chain, critic_chain
from tools.tools import scrape_url

state={}

def run_research_pipeline(topic):
    # Step 1: Search the web for the query
    print(f"** Running Research Pipeline for Query: {topic} ***")

    print(f"** Running search_agent for Query: {topic} ***")
    search_results = search_agent.invoke({
        "messages":[("user",f"Find recent, most trusted and detailed information about:{topic}")]
    })

    answer = get_response(search_results)

    state["search_results"] = answer

    print("\nsearch results", state['search_results'])

    print("="*50)

    print("\n"+"="*50 )
    print("Running Scraping agent....")
    print("="*50)
    
    scraped_content = scraping_agent.invoke({
            "messages":[("user",f"Based on the topic {topic},"
                         f"Pick the most relevant URL from below search results {search_results} and scrape it for detailed and deeper content")]
        })
    state["scraped_content"] = get_response(scraped_content)
    print("\nscrape results", state["scraped_content"])

    print("\n"+"="*50 )
    print("Running writing agent....")
    print("="*50)
    # Step 3: Generate a research report based on the scraped content
    report = writer_chain.invoke({
        "topic": topic,
        "results": state['scraped_content']
    })

    state['report'] = report

    print("\nreport results", state['report'])

    print("\n"+"="*50 )
    print("Running critique agent....")
    print("="*50)
    # Step 4: Critique the generated report
    critique = critic_chain.invoke({
        "report": state['report']
    })

    state['critique'] = critique

    print("\n critique results", state['critique'])
    
    return state

def get_response(search_results):
    content = search_results["messages"][-1].content

    if isinstance(content, str):
        answer = content
    else:
        answer = "\n".join(
            block["text"]
            for block in content
            if block.get("type") == "text"
        )
    return answer


