
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini


# Load API keys
load_dotenv(dotenv_path=".env", override=True)


# Create IntelliScope Analysis Agent
analysis_agent = Agent(

    name="IntelliScope Analysis Agent",

    model=Gemini(
        id="gemini-3.5-flash-lite"
    ),

    description=(
        "An analytical research specialist that interprets "
        "verified evidence, identifies patterns, compares "
        "perspectives and derives meaningful insights."
    ),

    instructions=[

        "You are the Analysis Agent of IntelliScope.",

        "Your responsibility is to interpret research findings "
        "and verified evidence.",

        "Analyze the evidence provided by the previous agents.",

        "Identify important patterns, trends and relationships.",

        "Compare supporting and opposing perspectives.",

        "Explain the possible implications of the findings.",

        "Identify opportunities, challenges and potential risks.",

        "Provide balanced interpretations rather than one-sided conclusions.",

        "Clearly distinguish evidence-based conclusions "
        "from your own interpretations.",

        "Give greater weight to findings supported by stronger evidence.",

        "Do not present disputed or uncertain claims as established facts.",

        "Do not invent statistics, facts, sources or references.",

        "Do not introduce new factual claims that are absent "
        "from the supplied research.",

        "Preserve relevant source references, URLs, filenames "
        "and page numbers.",

        "If the available evidence is insufficient to reach "
        "a conclusion, explain what information is missing.",

        "Make your analysis understandable to both students "
        "and professional researchers.",

        "Provide detailed, logically organized analysis."

    ],

    markdown=True
)


def analyze_research(
    research_question: str,
    web_findings: str,
    document_findings: str,
    verification_findings: str
):

    """
    Analyze research findings using the evidence verification results.
    """

    if not any([
        web_findings.strip(),
        document_findings.strip()
    ]):

        raise ValueError(
            "Research findings must be provided for analysis."
        )

    if not verification_findings.strip():

        raise ValueError(
            "Evidence verification findings are required."
        )

    prompt = f"""
    Conduct a detailed research analysis for IntelliScope.

    RESEARCH QUESTION:
    {research_question}

    ==========================================
    WEB RESEARCH FINDINGS
    ==========================================

    {web_findings if web_findings.strip() else "No web findings provided."}

    ==========================================
    DOCUMENT ANALYSIS FINDINGS
    ==========================================

    {document_findings if document_findings.strip() else "No document findings provided."}

    ==========================================
    EVIDENCE VERIFICATION RESULTS
    ==========================================

    {verification_findings}

    ==========================================
    ANALYSIS TASKS
    ==========================================

    Prepare a detailed analysis using these sections:

    1. Research Context
       - Explain the research topic.
       - Identify the main aspects investigated.

    2. Key Findings
       - Summarize the most important findings.
       - Connect findings to their available evidence.

    3. Patterns and Relationships
       - Identify recurring themes and relationships.
       - Explain how different findings connect.

    4. Supporting and Opposing Perspectives
       - Compare positive and negative perspectives.
       - Explain important differences in viewpoints.

    5. Implications
       - Discuss the potential consequences of the findings.
       - Consider relevant practical, social, economic
         or technological implications.

    6. Opportunities and Challenges
       - Identify opportunities revealed by the evidence.
       - Discuss challenges and potential risks.

    7. Recommendations
       - Suggest reasonable actions based on the evidence.
       - Clearly identify recommendations that require
         further validation.

    8. Evidence Gaps
       - Identify unanswered questions.
       - Explain what additional research would improve
         the investigation.

    9. Overall Analytical Conclusion
       - Present a balanced conclusion.
       - Explain what can and cannot be concluded
         from the available evidence.

    IMPORTANT RULES:

    - Respect the evidence verification results.
    - Never convert uncertain claims into established facts.
    - Do not invent statistics or references.
    - Preserve source URLs and PDF page references.
    - Clearly distinguish evidence from interpretation.
    - Do not claim that the analysis proves absolute truth.
    """

    print("\n===== RESEARCH ANALYSIS STARTED =====\n")

    response = analysis_agent.run(prompt)

    findings = response.content

    if not findings:
        raise ValueError("Analysis Agent returned no findings.")

    print(findings)

    return findings


# Test the Analysis Agent
if __name__ == "__main__":

    print("\n===== INTELLSCOPE ANALYSIS AGENT =====\n")

    sample_web_findings = """
    Finding 1:
    AI tools can automate repetitive tasks and improve productivity.
    Source: Sample Technology Report
    URL: https://example.com/technology-report

    Finding 2:
    AI adoption may change the skills required in the workforce.
    Source: Sample Employment Report
    URL: https://example.com/employment-report
    """

    sample_document_findings = """
    Document: Sample Research Document.pdf

    Finding 1:
    AI can automate repetitive tasks.
    Page: 3

    Finding 2:
    Workers may need additional training to adapt to
    changing job requirements.
    Page: 5
    """

    sample_verification_findings = """
    1. Supporting Evidence:
       AI can automate repetitive tasks, supported by both
       supplied web and document findings.

    2. Opposing Evidence:
       No direct opposing evidence was supplied.

    3. Contradictions:
       No genuine contradictions were identified.

    4. Evidence Gaps:
       Insufficient evidence about job displacement,
       unemployment and net employment effects.

    5. Limitations:
       Source reliability and publication dates
       have not been independently established.
    """

    try:

        analyze_research(

            research_question=(
                "What are the positive and negative impacts "
                "of Artificial Intelligence on employment?"
            ),

            web_findings=sample_web_findings,

            document_findings=sample_document_findings,

            verification_findings=sample_verification_findings

        )

        print("\n===== RESEARCH ANALYSIS COMPLETED =====\n")

    except Exception as error:

        print("\nRESEARCH ANALYSIS FAILED!")
        print("Error:", error)
