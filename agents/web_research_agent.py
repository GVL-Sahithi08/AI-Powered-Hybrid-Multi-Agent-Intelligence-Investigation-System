
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini

from tools.web_search import search_web

load_dotenv(dotenv_path=".env", override=True)


# Gemini-powered research synthesis agent
web_research_agent = Agent(
    name="IntelliScope Web Research Agent",
    model=Gemini(id="gemini-3.5-flash-lite"),
    description=(
        "An AI research agent that analyzes web search results "
        "and produces balanced, evidence-linked findings."
    ),
    instructions=[
        "You are the Web Research Agent of IntelliScope.",
        "Analyze only the supplied search results.",
        "Present both supporting and opposing perspectives.",
        "Use source IDs such as [S1] when discussing evidence.",
        "Connect factual claims to the relevant source IDs.",
        "Do not invent facts, statistics, dates, titles, or URLs.",
        "Do not treat search snippets as complete articles.",
        "Distinguish reported facts from your interpretation.",
        "Identify missing, weak, or uncertain evidence.",
        "Do not claim that a source independently verifies a fact "
        "unless the supplied information establishes that.",
        "Organize findings into clear sections."
    ],
    markdown=True
)


def research_web(research_question: str, research_plan: str = ""):

    print("\n===== WEB RESEARCH STARTED =====\n")

    # Prepare focused search queries
    search_queries = [
        research_question,
        f"{research_question} India reports statistics evidence"
    ]

    # Retrieve actual results directly from Tavily
    search_response = search_web(queries=search_queries)

    results = search_response.get("results", [])

    if not results:
        raise ValueError("Tavily returned no web search results.")

    # Assign stable source IDs and preserve original metadata
    source_records = []

    for index, result in enumerate(results, start=1):
        source_records.append({
            "source_id": f"S{index}",
            "title": result.get("title") or "Untitled source",
            "url": result.get("url") or "URL unavailable",
            "content": result.get("content") or "",
            "search_query": result.get("search_query") or "",
            "score": result.get("score")
        })

    # Prepare source information for Gemini
    source_context = ""

    for source in source_records:
        source_context += f"""
SOURCE ID: [{source['source_id']}]
TITLE: {source['title']}
URL: {source['url']}
SEARCH QUERY: {source['search_query']}
CONTENT:
{source['content']}

----------------------------------------
"""

    prompt = f"""
You are conducting web research for IntelliScope.

RESEARCH QUESTION:
{research_question}

COORDINATOR INVESTIGATION PLAN:
{research_plan if research_plan.strip() else "No additional plan provided."}

WEB SEARCH RESULTS:
{source_context}

YOUR TASK:

1. Investigate the research question using the supplied results.
2. Present supporting evidence and positive perspectives.
3. Present opposing evidence, risks, and negative perspectives.
4. Identify important findings and relevant statistics.
5. Reference the supplied source IDs, for example [S1].
6. Explain which claims have limited or insufficient evidence.
7. Distinguish facts reported by sources from your own analysis.
8. Do not invent information or introduce outside references.
9. Remember that search snippets are not complete articles.

Use these sections:

1. Research Overview
2. Supporting Evidence
3. Opposing Evidence
4. Important Statistics and Findings
5. Evidence Gaps and Uncertainties
6. Preliminary Conclusion

IMPORTANT:
Use only the source IDs provided above.
Do not create or modify source URLs.
"""

    # Ask Gemini to synthesize the collected evidence
    response = web_research_agent.run(prompt)

    findings = response.content

    if not findings:
        raise ValueError("Web Research Agent returned no findings.")

    # Generate references directly from Tavily data.
    # This prevents Gemini from accidentally losing or changing URLs.
    references = "\n\n## Original Web Sources\n\n"

    for source in source_records:
        references += (
            f"- **[{source['source_id']}] {source['title']}**\n"
            f"  URL: {source['url']}\n"
        )

    final_findings = str(findings) + references

    print(final_findings)

    return final_findings


if __name__ == "__main__":

    question = input("\nEnter your research question: ")

    try:
        findings = research_web(research_question=question)
        print("\nWeb research completed successfully!")

    except Exception as error:
        print("\nWEB RESEARCH FAILED!")
        print("Error:", error)
