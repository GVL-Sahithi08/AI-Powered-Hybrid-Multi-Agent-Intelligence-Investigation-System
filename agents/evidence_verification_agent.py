

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini


# Load API keys
load_dotenv(dotenv_path=".env", override=True)


# Create IntelliScope Evidence Verification Agent
evidence_verification_agent = Agent(

    name="IntelliScope Evidence Verification Agent",

    model=Gemini(
        id="gemini-3.5-flash-lite"
    ),

    description=(
        "An evidence verification specialist that evaluates "
        "source quality, supporting evidence, opposing evidence, "
        "duplicate sources, contradictions and uncertainty."
    ),

    instructions=[

        "You are the Evidence Verification Agent of IntelliScope.",

        "Evaluate evidence supplied by the Web Research Agent "
        "and Document Analysis Agent.",

        "Compare web findings and document findings carefully.",

        "Identify claims supported by multiple supplied sources.",

        "Identify evidence that opposes or challenges a claim.",

        "Detect genuine contradictions between findings.",

        "Do not label findings contradictory when they refer "
        "to different populations, periods, locations, "
        "definitions or measurements.",

        "Identify unsupported claims and explain what evidence "
        "would be required to assess them.",

        "Do not treat the absence of evidence as evidence "
        "that a claim is false.",

        "Evaluate source quality only using information "
        "explicitly available in the supplied findings.",

        "Classify source types when possible, such as academic "
        "paper, government report, institutional report, "
        "news article, blog, social-media post or unknown.",

        "Do not assume that a source is reliable merely because "
        "it appears in an academic-looking publication.",

        "Do not assume that a source is unreliable solely "
        "because it is a news article.",

        "Identify duplicate URLs and repeated source records.",

        "Treat different URLs as potentially related sources "
        "when their titles or descriptions indicate that they "
        "may reproduce the same underlying report.",

        "Do not count repeated coverage of the same original "
        "report as independent corroboration.",

        "Preserve exact source IDs, titles and URLs.",

        "Preserve PDF filenames and page numbers.",

        "Never invent sources, URLs, quotations, dates, "
        "statistics or page numbers.",

        "Do not claim that you opened or independently examined "
        "a webpage or PDF unless its actual contents were supplied.",

        "A search-result snippet is not equivalent to a complete "
        "article or research paper.",

        "A claim supported by a search snippet must be described "
        "as provisionally supported by the supplied snippet.",

        "Distinguish source attribution from independent verification.",

        "Do not claim that sources independently corroborate "
        "a finding unless their independence is established.",

        "For numerical claims, inspect whether the supplied "
        "information identifies the population, time period, "
        "measurement, unit and original source.",

        "Flag statistics that lack sufficient context or "
        "traceable primary evidence.",

        "Distinguish correlation from causation.",

        "Do not label a claim absolutely true or false.",

        "Confidence assessments must describe the strength "
        "of the supplied evidence, not the probability "
        "that a claim is true.",

        "Use cautious and precise language.",

        "Clearly explain evidence limitations and uncertainty."

    ],

    markdown=True
)


def verify_evidence(
    research_question: str,
    web_findings: str,
    document_findings: str
):

    """
    Evaluate evidence quality, supporting and opposing findings,
    duplicate sources and contradictions.
    """

    # Check whether evidence has been provided
    if not web_findings.strip() and not document_findings.strip():

        raise ValueError(
            "At least one evidence source must be provided."
        )

    # Prepare the verification prompt
    prompt = f"""
    Perform a detailed evidence verification investigation
    for IntelliScope.

    RESEARCH QUESTION:
    {research_question}

    ==========================================
    WEB RESEARCH AGENT FINDINGS
    ==========================================

    {web_findings if web_findings.strip() else "No web findings provided."}

    ==========================================
    DOCUMENT ANALYSIS AGENT FINDINGS
    ==========================================

    {document_findings if document_findings.strip() else "No document findings provided."}

    ==========================================
    VERIFICATION TASKS
    ==========================================

    Prepare a structured report using the following sections.

    1. Verification Overview

       - Describe the evidence received.
       - State whether web and PDF evidence are available.
       - Clarify whether the assessment uses full source contents
         or only summaries and search snippets.

    2. Source Inventory and Quality Assessment

       For each identifiable web source:

       - Preserve its exact source ID.
       - Preserve its title and URL.
       - Identify its apparent source type, if possible.
       - Assess the information available about its quality.
       - Identify missing publication dates or other metadata.
       - Clearly state when reliability cannot be determined.

       For PDF sources:

       - Preserve filenames and page references.
       - Distinguish claims stated by the document from
         independently supported claims.

    3. Duplicate and Related Sources

       - Identify identical URLs.
       - Identify repeated source titles.
       - Flag potentially related sources that may reproduce
         the same original research or report.
       - Do not assume different URLs mean independent evidence.
       - Explain how duplication affects corroboration.

    4. Supporting Evidence

       - Identify important claims supported by supplied evidence.
       - Explain which source IDs or PDF pages support them.
       - Distinguish direct support from indirect support.
       - Use cautious wording when only snippets are available.

    5. Opposing Evidence

       - Identify evidence that challenges important claims.
       - Explain differences in findings and perspectives.
       - Identify conflicting measurements or interpretations.

    6. Numerical and Statistical Claim Assessment

       Examine important statistics individually.

       Check whether the supplied information identifies:

       - Original source
       - Population or group measured
       - Time period
       - Measurement and unit
       - Methodology or context

       Flag statistics with missing context.
       Do not silently accept precise numbers without evidence.

    7. Contradictions

       - Identify genuine conflicting statements.
       - Cite relevant source IDs and page references.
       - Check whether differences arise from distinct
         time periods, definitions, populations or contexts.
       - Distinguish genuine contradictions from different findings.

    8. Unsupported and Uncertain Claims

       - Identify claims without sufficient evidence.
       - Explain why the available information is inadequate.
       - Specify what additional evidence is needed.
       - Do not interpret missing evidence as proof of falsity.

    9. Evidence Assessment

       Classify important claims using these labels:

       - Supported by provided evidence
       - Disputed by provided evidence
       - Uncertain / insufficient evidence
       - Not independently verified

       Explain the reason for each classification.

       Do not use "independently verified" merely because
       multiple source IDs appear beside a claim.

    10. Overall Verification Summary

       - Identify the strongest available evidence.
       - Highlight source-quality concerns.
       - Summarize duplicate-source concerns.
       - Identify major disagreements.
       - Explain what requires further investigation.

    IMPORTANT RULES:

    - Base all assessments only on supplied information.
    - Preserve exact source IDs, titles and URLs.
    - Preserve PDF filenames and page numbers.
    - Never invent missing metadata.
    - Do not claim to have opened external webpages.
    - Do not claim to have independently verified statistics.
    - Distinguish association from causation.
    - Do not overstate the strength of evidence.
    """

    print("\n===== EVIDENCE VERIFICATION STARTED =====\n")

    response = evidence_verification_agent.run(prompt)

    findings = response.content

    if not findings:
        raise ValueError(
            "Evidence Verification Agent returned no findings."
        )

    print(findings)

    return findings


# Test the Evidence Verification Agent
if __name__ == "__main__":

    print(
        "\n===== INTELLSCOPE EVIDENCE VERIFICATION AGENT =====\n"
    )

    sample_web_findings = """
    Finding 1:
    AI tools can automate repetitive tasks and improve productivity.

    Source ID: S1
    Source: Sample Technology Report
    URL: https://example.com/technology-report

    Finding 2:
    AI adoption may also change the skills required in the workforce.

    Source ID: S2
    Source: Sample Employment Report
    URL: https://example.com/employment-report

    Finding 3:
    AI tools can automate repetitive tasks and improve productivity.

    Source ID: S3
    Source: Sample Technology Report
    URL: https://example.com/technology-report
    """

    sample_document_findings = """
    Document: Sample Research Document.pdf

    Finding 1:
    The document states that AI can automate repetitive tasks.

    Page: 3

    Finding 2:
    The document states that workers may need additional training
    to adapt to changing job requirements.

    Page: 5
    """

    try:

        verify_evidence(
            research_question=(
                "What are the positive and negative impacts "
                "of Artificial Intelligence on employment?"
            ),

            web_findings=sample_web_findings,

            document_findings=sample_document_findings
        )

        print(
            "\n===== EVIDENCE VERIFICATION COMPLETED =====\n"
        )

    except Exception as error:

        print("\nEVIDENCE VERIFICATION FAILED!")
        print("Error:", error)
