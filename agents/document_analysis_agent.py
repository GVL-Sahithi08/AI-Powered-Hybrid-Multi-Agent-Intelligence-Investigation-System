
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini

from tools.pdf_reader import extract_pdf_text


# Load API keys
load_dotenv(dotenv_path=".env", override=True)


# Create IntelliScope Document Analysis Agent
document_analysis_agent = Agent(

    name="IntelliScope Document Analysis Agent",

    model=Gemini(
        id="gemini-3.5-flash-lite"
    ),

    description=(
        "An AI document analysis specialist that extracts "
        "important information and evidence from uploaded PDFs."
    ),

    instructions=[
        "You are the Document Analysis Agent of IntelliScope.",

        "Analyze the PDF content provided to you carefully.",

        "Identify the document's purpose and main topics.",

        "Extract important facts, findings, requirements, "
        "conditions, dates and figures.",

        "Organize findings into meaningful categories.",

        "Preserve the exact page number for every important finding.",

        "Include short supporting excerpts from the document "
        "when useful.",

        "Do not invent facts, statistics, quotations or page numbers.",

        "Clearly identify missing, ambiguous or incomplete information.",

        "Distinguish facts explicitly stated in the document "
        "from your own interpretations.",

        "Do not assume that a document's claims are independently verified.",

        "Present your analysis in a clear, structured format."
    ],

    markdown=True
)


def analyze_document(pdf_path: str):

    """
    Extract PDF content and send it to the Document Analysis Agent.
    """

    # Extract text using our existing PDF reader
    extracted_data = extract_pdf_text(pdf_path)

    if not extracted_data["pages"]:
        raise ValueError(
            "No readable text was found in this PDF."
        )

    # Prepare page-labelled content
    document_content = ""

    for page in extracted_data["pages"]:

        document_content += (
            f"\n\n--- PAGE {page['page_number']} ---\n"
            f"{page['text']}"
        )

    # Create the analysis prompt
    prompt = f"""
    Analyze the following PDF document for IntelliScope.

    DOCUMENT NAME: {extracted_data['filename']}

    TOTAL PAGES: {extracted_data['total_pages']}

    PAGES WITH EXTRACTED TEXT: {extracted_data['extracted_pages']}

    DOCUMENT CONTENT:

    {document_content}

    Provide your analysis using these sections:

    1. Document Overview
    2. Main Topics
    3. Key Findings
    4. Important Facts and Requirements
    5. Dates, Figures and Conditions
    6. Page-wise Evidence
    7. Missing or Ambiguous Information
    8. Overall Document Summary

    Include page numbers for all important findings.
    Use only the information available in the document.
    """

    print("\n===== DOCUMENT ANALYSIS STARTED =====\n")

    # Send document content to Gemini
    response = document_analysis_agent.run(prompt)

    findings = response.content

    if not findings:
        raise ValueError("Document Analysis Agent returned no findings.")

    print(findings)

    return findings


# Test the Document Analysis Agent
if __name__ == "__main__":

    print("\n===== INTELLSCOPE DOCUMENT ANALYSIS AGENT =====\n")

    pdf_path = input("Enter the PDF file path: ")

    try:

        analyze_document(pdf_path)

        print("\n===== DOCUMENT ANALYSIS COMPLETED =====\n")

    except Exception as error:

        print("\nDOCUMENT ANALYSIS FAILED!")
        print("Error:", error)
