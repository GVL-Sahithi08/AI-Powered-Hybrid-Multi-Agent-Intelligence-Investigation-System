
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini


# Load API keys
load_dotenv(dotenv_path=".env", override=True)


# Create IntelliScope Report Generation Agent
report_generation_agent = Agent(

    name="IntelliScope Report Generation Agent",

    model=Gemini(
        id="gemini-3.5-flash-lite"
    ),

    description=(
        "A professional research report specialist that "
        "combines research findings, evidence assessments "
        "and analytical insights into a detailed report."
    ),

    instructions=[

        "You are the Report Generation Agent of IntelliScope.",

        "Generate a complete, professional and well-structured "
        "research report.",

        "Use the findings supplied by all previous agents.",

        "Treat Evidence Verification results as the authority "
        "for evidence strength and uncertainty labels.",

        "Never upgrade an uncertain or disputed claim into "
        "a confirmed finding.",

        "Preserve the distinction between reported claims, "
        "supported findings, disputed findings and interpretations.",

        "If a statistic is classified as uncertain, explicitly "
        "describe it as a figure reported by the supplied source "
        "rather than an established fact.",

        "If evidence is only a search snippet or agent summary, "
        "do not describe it as independently verified.",

        "Do not claim to have independently opened or examined "
        "external webpages unless their full contents were supplied.",

        "Preserve exact source IDs, titles, URLs, PDF filenames "
        "and page numbers.",

        "Keep source IDs such as [S1] attached to the claims "
        "they support whenever available.",

        "Do not treat duplicate source records as independent "
        "corroboration.",

        "Distinguish correlation from causation.",

        "Do not invent facts, statistics, quotations, references "
        "or page numbers.",

        "Include both supporting and opposing perspectives.",

        "Present contradictions and disputed claims clearly.",

        "Include analytical insights, implications and recommendations.",

        "Clearly identify recommendations that are interpretations "
        "rather than directly established findings.",

        "Include research limitations and unanswered questions.",

        "Do not claim that the report establishes absolute truth.",

        "Use professional language and clear Markdown formatting.",

        "Make the report detailed, balanced and understandable "
        "to students, researchers and professionals."

    ],

    markdown=True
)


def generate_research_report(

    research_question: str,

    web_findings: str,

    document_findings: str,

    verification_findings: str,

    analysis_findings: str

):

    """
    Generate the final IntelliScope research report.
    """

    if not web_findings.strip() and not document_findings.strip():

        raise ValueError(
            "At least one research source is required."
        )

    if not verification_findings.strip():

        raise ValueError(
            "Evidence verification results are required."
        )

    if not analysis_findings.strip():

        raise ValueError(
            "Analysis findings are required."
        )

    prompt = f"""
    Generate a comprehensive research report for IntelliScope.

    RESEARCH QUESTION:
    {research_question}

    ==================================================
    WEB RESEARCH FINDINGS
    ==================================================

    {web_findings if web_findings.strip() else "No web findings provided."}

    ==================================================
    DOCUMENT ANALYSIS FINDINGS
    ==================================================

    {document_findings if document_findings.strip() else "No document findings provided."}

    ==================================================
    EVIDENCE VERIFICATION RESULTS
    ==================================================

    {verification_findings}

    ==================================================
    ANALYSIS AGENT RESULTS
    ==================================================

    {analysis_findings}

    ==================================================
    EVIDENCE PRECEDENCE RULES
    ==================================================

    Follow these rules when preparing the report:

    1. Evidence Verification results determine the strength
       and classification of each claim.

    2. Analysis findings provide interpretation and implications,
       but cannot upgrade the evidence classification.

    3. Web and PDF findings provide the underlying supplied evidence.

    4. When agents disagree about evidence strength, use the
       more cautious classification from the verification results.

    5. Duplicate sources must not be counted as independent
       corroboration.

    6. Preserve the distinction between:
       - Supported by provided evidence
       - Disputed by provided evidence
       - Uncertain / insufficient evidence
       - Not independently verified

    7. Never silently remove important uncertainty or limitations.

    ==================================================
    FINAL REPORT STRUCTURE
    ==================================================

    # 1. Research Title

    Create a meaningful title based on the research question.

    # 2. Executive Summary

    Summarize the research objective, major findings,
    important disagreements and overall conclusions.

    Mention important evidence limitations.

    # 3. Research Background

    Explain the topic and why it is important.

    # 4. Research Methodology

    Explain how web search findings and uploaded PDF documents
    were used.

    State clearly whether PDF documents were supplied.

    Do not claim that methods were used if they were not supplied.

    # 5. Key Research Findings

    Present the most important findings.

    Keep source IDs attached to the relevant claims.

    # 6. Supporting Evidence

    Explain evidence supporting important claims.

    Preserve source IDs, titles, URLs, filenames and page numbers.

    Clearly distinguish provisional support from stronger support.

    # 7. Opposing Evidence and Alternative Perspectives

    Present findings that challenge or question the claims.

    If no opposing evidence was supplied, state that clearly.

    Do not interpret missing evidence as proof that opposing
    evidence does not exist.

    # 8. Contradictions and Disputed Claims

    Explain genuine disagreements between the sources.

    Distinguish genuine contradictions from differences
    in definitions, populations and time periods.

    # 9. Detailed Analysis and Insights

    Present patterns, relationships and implications.

    Distinguish correlation from causation.

    Clearly label interpretations that go beyond direct evidence.

    # 10. Opportunities and Challenges

    Discuss important opportunities, challenges and risks.

    Link them to supplied findings where possible.

    # 11. Recommendations

    Provide practical recommendations based on available evidence.

    Distinguish evidence-based recommendations from suggestions
    that require further validation.

    # 12. Evidence Gaps and Limitations

    Explain missing information, weak sources, duplicate sources,
    uncertainty and unanswered research questions.

    # 13. Conclusion

    Present a balanced conclusion.

    Explain what can and cannot be concluded from the evidence.

    # 14. References

    List all supplied web sources and uploaded documents.

    Preserve exact source IDs, titles and URLs.

    Preserve PDF filenames and relevant page references.

    Do not invent references or modify URLs.

    ==================================================
    FINAL QUALITY CONTROL
    ==================================================

    Before completing the report, check:

    - Are uncertain statistics described cautiously?
    - Are disputed claims clearly identified?
    - Are duplicate sources treated as one source?
    - Are source IDs retained beside relevant claims?
    - Are exact URLs preserved?
    - Are PDF page references retained?
    - Are interpretations distinguished from supplied evidence?
    - Are missing opposing findings acknowledged honestly?
    - Are limitations included in the conclusion?

    If information is unavailable, say so instead of guessing.

    The final report must be detailed, balanced and readable.
    """

    print(
        "\n===== FINAL RESEARCH REPORT GENERATION STARTED =====\n"
    )

    response = report_generation_agent.run(prompt)

    report = response.content

    if not report:
        raise ValueError(
            "Report Generation Agent returned no report."
        )

    print(report)

    return report


# Test the Report Generation Agent
if __name__ == "__main__":

    print(
        "\n===== INTELLSCOPE REPORT GENERATION AGENT =====\n"
    )

    sample_web_findings = """
    Finding 1:
    AI tools can automate repetitive tasks and improve productivity.

    Source ID: S1
    Source: Sample Technology Report
    URL: https://example.com/technology-report

    Finding 2:
    AI adoption may change workforce skill requirements.

    Source ID: S2
    Source: Sample Employment Report
    URL: https://example.com/employment-report
    """

    sample_document_findings = """
    Document: Sample Research Document.pdf

    Finding 1:
    AI can automate repetitive tasks.
    Page: 3

    Finding 2:
    Workers may need additional training.
    Page: 5
    """

    sample_verification_findings = """
    Supporting Evidence:
    AI can automate repetitive tasks, supported by supplied
    web and document findings.

    Evidence Assessment:
    Claim 1: Supported by provided evidence.
    Claim 2: Supported by provided evidence.

    Opposing Evidence:
    No direct opposing evidence was supplied.

    Contradictions:
    No genuine contradictions were identified.

    Evidence Gaps:
    Insufficient evidence about job displacement,
    unemployment and net employment effects.

    Limitations:
    Source reliability and publication dates have not
    been independently established.
    """

    sample_analysis_findings = """
    Key Findings:
    AI can automate repetitive tasks and may improve productivity.

    Patterns:
    Changing job requirements are associated with a need
    for additional workforce training.

    Opportunities:
    Productivity improvements and workforce upskilling.

    Challenges:
    Workforce adaptation and training requirements.

    Recommendations:
    Organizations should evaluate workforce training programs.

    Evidence Gaps:
    No sufficient evidence about net employment effects.

    Conclusion:
    AI may create operational benefits while introducing
    workforce adaptation challenges. Net employment effects
    cannot be established from the supplied evidence.
    """

    try:

        generate_research_report(

            research_question=(
                "What are the positive and negative impacts "
                "of Artificial Intelligence on employment?"
            ),

            web_findings=sample_web_findings,

            document_findings=sample_document_findings,

            verification_findings=sample_verification_findings,

            analysis_findings=sample_analysis_findings

        )

        print(
            "\n===== FINAL RESEARCH REPORT COMPLETED =====\n"
        )

    except Exception as error:

        print("\nREPORT GENERATION FAILED!")
        print("Error:", error)
