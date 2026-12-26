
from pathlib import Path
from datetime import datetime
import re

from agents.coordinator import coordinate_research
from agents.web_research_agent import research_web
from agents.document_analysis_agent import analyze_document
from agents.evidence_verification_agent import verify_evidence
from agents.analysis_agent import analyze_research
from agents.report_generation_agent import generate_research_report


def run_research(research_question: str, pdf_paths=None, progress_callback=None):

    # Send progress updates to the Streamlit dashboard
    def update_progress(agent, status, message):
        if progress_callback:
            progress_callback(agent, status, message)

    # Execute an agent and report its status
    def execute_agent(agent, running_message, completed_message, function, *args, **kwargs):

        update_progress(agent, "running", running_message)

        try:
            result = function(*args, **kwargs)

        except Exception as error:
            update_progress(
                agent,
                "failed",
                f"Error: {str(error)[:250]}"
            )
            raise

        update_progress(agent, "completed", completed_message)

        return result

    # Validate research question
    if not research_question or not research_question.strip():
        raise ValueError("Research question cannot be empty.")

    if pdf_paths is None:
        pdf_paths = []

    print("\n" + "=" * 60)
    print("       INTELLSCOPE RESEARCH WORKFLOW")
    print("=" * 60)

    # STEP 1: Coordinator Agent
    print("\n[STEP 1/6] Coordinator Agent")

    research_plan = execute_agent(
        "Coordinator Agent",
        "Planning the investigation",
        "Investigation plan created",
        coordinate_research,
        research_question
    )

    # STEP 2: Web Research Agent
    print("\n[STEP 2/6] Web Research Agent")

    web_findings = execute_agent(
        "Web Research Agent",
        "Searching and analyzing online sources",
        "Web research completed",
        research_web,
        research_question=research_question,
        research_plan=research_plan
    )

    # STEP 3: Document Analysis Agent
    print("\n[STEP 3/6] Document Analysis Agent")

    document_results = []

    if pdf_paths:

        def analyze_uploaded_documents():
            for pdf_path in pdf_paths:
                print(f"\nAnalyzing PDF: {pdf_path}")

                document_result = analyze_document(pdf_path)

                document_results.append(document_result)

            return "\n\n".join(document_results)

        document_findings = execute_agent(
            "Document Analysis Agent",
            f"Analyzing {len(pdf_paths)} uploaded PDF document(s)",
            "PDF analysis completed",
            analyze_uploaded_documents
        )

    else:
        document_findings = ""

        update_progress(
            "Document Analysis Agent",
            "skipped",
            "No PDF documents uploaded"
        )

        print("\nNo PDFs supplied. Skipping document analysis.")

    # STEP 4: Evidence Verification Agent
    print("\n[STEP 4/6] Evidence Verification Agent")

    verification_findings = execute_agent(
        "Evidence Verification Agent",
        "Checking evidence quality and contradictions",
        "Evidence verification completed",
        verify_evidence,
        research_question=research_question,
        web_findings=web_findings,
        document_findings=document_findings
    )

    # STEP 5: Analysis Agent
    print("\n[STEP 5/6] Analysis Agent")

    analysis_findings = execute_agent(
        "Analysis Agent",
        "Comparing findings and identifying insights",
        "Research analysis completed",
        analyze_research,
        research_question=research_question,
        web_findings=web_findings,
        document_findings=document_findings,
        verification_findings=verification_findings
    )

    # STEP 6: Report Generation Agent
    print("\n[STEP 6/6] Report Generation Agent")

    final_report = execute_agent(
        "Report Generation Agent",
        "Preparing the final research report",
        "Final research report generated",
        generate_research_report,
        research_question=research_question,
        web_findings=web_findings,
        document_findings=document_findings,
        verification_findings=verification_findings,
        analysis_findings=analysis_findings
    )

    # Save final report
    base_directory = Path(__file__).resolve().parents[1]

    reports_directory = base_directory / "reports"
    reports_directory.mkdir(parents=True, exist_ok=True)

    slug = re.sub(
        r"[^a-zA-Z0-9]+",
        "_",
        research_question.lower()
    ).strip("_")

    slug = slug[:60] or "research_report"

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    report_filename = f"{slug}_{timestamp}.md"

    report_path = reports_directory / report_filename

    report_path.write_text(final_report, encoding="utf-8")

    print("\n" + "=" * 60)
    print("       INTELLSCOPE INVESTIGATION COMPLETED")
    print("=" * 60)

    print("\nFinal report saved successfully!")
    print("Report location:", report_path)

    return {
        "research_question": research_question,
        "research_plan": research_plan,
        "web_findings": web_findings,
        "document_findings": document_findings,
        "verification_findings": verification_findings,
        "analysis_findings": analysis_findings,
        "final_report": final_report,
        "report_path": str(report_path)
    }


if __name__ == "__main__":

    question = input("\nEnter your research question: ")

    pdf_choice = input("Do you want to upload PDFs? (yes/no): ").strip().lower()

    pdf_paths = []

    if pdf_choice == "yes":
        number_of_pdfs = int(input("How many PDFs? "))

        for index in range(number_of_pdfs):
            pdf_path = input(f"Enter PDF {index + 1} path: ").strip()
            pdf_paths.append(pdf_path)

    try:
        result = run_research(
            research_question=question,
            pdf_paths=pdf_paths
        )

        print("\nResearch workflow executed successfully!")

    except Exception as error:
        print("\nRESEARCH WORKFLOW FAILED!")
        print("Error:", error)
