from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools.tools import search, scrape_url


llm = ChatAnthropic(model="claude-haiku-5-5")

search_agent = create_agent(model=llm,tools=[search])

scraping_agent = create_agent(model=llm,tools=[scrape_url])

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer that writes excellent research reports."),
    ("user", """
    Write a detailed report about the below topic:

    Topic: {topic}

    Research Results: {results}

    Structure the report with an introduction, main body, and conclusion.
    Use clear headings and subheadings.
    Ensure the report is well-organized, informative, and engaging.
    Provide citations for any sources used in the research.
    """)
])

writer_chain = writer_prompt | llm | StrOutputParser()

critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert research critic that reviews research reports and provides constructive feedback."
    ),
    (
        "user",
        """
        Critique the following research report and provide detailed feedback:

        Report: {report}

        Give suggestions for improvement, highlight strengths and weaknesses,
        and provide recommendations for further research.

        Give one-line validation of the report at the end of your critique.
        """
    )
])

critic_chain = critic_prompt | llm | StrOutputParser()