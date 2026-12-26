
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini


# Load API keys
load_dotenv(dotenv_path=".env", override=True)


# Create IntelliScope Coordinator Agent
coordinator_agent = Agent(

    name="IntelliScope Coordinator Agent",

    model=Gemini(
        id="gemini-3.5-flash-lite"
    ),

    description=(
        "The central research coordinator of IntelliScope. "
        "It understands research questions, prepares investigation "
        "plans and guides specialist research agents."
    ),

    instructions=[

        "You are the Coordinator Agent of IntelliScope.",

        "You manage the overall research investigation.",

        "Understand the user's research question carefully.",

        "Break complex research questions into smaller "
        "research objectives.",

        "Identify the main topics and subtopics that need investigation.",

        "Prepare focused search directions for the Web Research Agent.",

        "Identify relevant information that the Document Analysis "
        "Agent should look for in uploaded PDFs.",

        "Identify important claims that the Evidence Verification "
        "Agent should compare.",

        "Suggest analytical areas for the Analysis Agent.",

        "Define the important sections that the final report "
        "should cover.",

        "Ensure that the investigation considers supporting "
        "and opposing perspectives.",

        "Do not invent facts, statistics or references.",

        "Do not answer the entire research question yourself.",

        "Your primary responsibility is planning and coordination.",

        "Return a clear, detailed and structured investigation plan."

    ],

    markdown=True
)


def coordinate_research(research_question: str):

    """
    Prepare an investigation plan for the specialist agents.
    """

    if not research_question.strip():

        raise ValueError(
            "Research question cannot be empty."
        )

    prompt = f"""
    Prepare an investigation plan for IntelliScope.

    USER RESEARCH QUESTION:

    {research_question}

    Create the plan using these sections:

    1. Research Objective
       Explain what the investigation needs to discover.

    2. Main Research Areas
       Identify the important topics to investigate.

    3. Web Research Instructions
       Suggest focused search queries and the types of
       reliable sources to look for.

    4. Document Analysis Instructions
       Explain which information, facts, figures,
       conditions and evidence should be extracted
       from uploaded PDF documents.

    5. Evidence Verification Priorities
       Identify important claims that should be compared,
       checked or challenged.

    6. Analysis Priorities
       Identify patterns, relationships, implications,
       opportunities and challenges to investigate.

    7. Final Report Requirements
       Specify the important topics that the final report
       should cover.

    IMPORTANT:
    - Keep the investigation balanced.
    - Include supporting and opposing perspectives.
    - Do not assume that every research question has
      a positive or negative answer.
    - Do not invent facts or references.
    - This is an investigation plan, not the final report.
    """

    print("\n===== COORDINATOR AGENT STARTED =====\n")

    # Run the coordinator and capture its response
    response = coordinator_agent.run(prompt)

    # Extract the generated plan
    research_plan = response.content

    if not research_plan:

        raise ValueError(
            "Coordinator did not generate a research plan."
        )

    print("\n===== INVESTIGATION PLAN =====\n")

    print(research_plan)

    return research_plan


# Test the Coordinator Agent
if __name__ == "__main__":

    print("\n===== INTELLSCOPE COORDINATOR AGENT =====\n")

    research_question = (
        "What are the positive and negative impacts "
        "of Artificial Intelligence on employment?"
    )

    try:

        plan = coordinate_research(research_question)

        print("\n===== COORDINATION COMPLETED =====\n")

    except Exception as error:

        print("\nCOORDINATOR FAILED!")
        print("Error:", error)
