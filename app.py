
import streamlit as st
from pathlib import Path
from workflows.research_workflow import run_research

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="IntelliScope | Research Intelligence",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
    /* Main application */
.stApp {
    background: #0b1120;
    color: #e5e7eb;
}

/* Main content */
.block-container {
    padding: 2.5rem 3rem;
    max-width: 1500px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #111a2e;
    border-right: 1px solid #26344d;
}

section[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

/* Headings */
h1, h2, h3, h4 {
    color: #f8fafc !important;
}

p, label, .stMarkdown {
    color: #cbd5e1;
}

/* Hero section */
.hero {
    padding: 35px;
    border-radius: 16px;
    background: linear-gradient(120deg, #172554, #312e81);
    border: 1px solid #3730a3;
    margin-bottom: 30px;
}

.hero h1 {
    color: #ffffff !important;
    font-size: 36px;
    font-weight: 700;
}

.hero p {
    color: #c7d2fe !important;
    font-size: 16px;
}

/* Metric cards */
.metric-card {
    padding: 24px;
    min-height: 125px;
    border-radius: 14px;
    background: #172338;
    border: 1px solid #293a56;
}

.metric-label {
    color: #94a3b8 !important;
    font-size: 14px;
}

.metric-value {
    color: #ffffff !important;
    font-size: 32px;
    font-weight: 700;
    margin-top: 10px;
}

/* Agent cards */
.metric-card h3 {
    color: #f8fafc !important;
    font-size: 19px;
    margin-bottom: 12px;
}

.metric-card p {
    color: #aebdd1 !important;
    font-size: 14px;
    line-height: 1.6;
}

/* Inputs */
.stTextArea textarea,
.stTextInput input {
    background: #172338 !important;
    color: #ffffff !important;
    border: 1px solid #34445f !important;
    border-radius: 10px;
}

/* Buttons */
.stButton button {
    background: #4f46e5;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 20px;
    font-weight: 600;
}

.stButton button:hover {
    background: #6366f1;
    color: white;
    border: none;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: #172338;
    border: 1px dashed #475569;
    border-radius: 12px;
    padding: 15px;
}

/* Dividers */
hr {
    border-color: #29364c;
}

/* File uploader */
[data-testid="stFileUploader"] section {
    background: #172338 !important;
    border: 1px dashed #64748b !important;
    border-radius: 12px !important;
}

[data-testid="stFileUploader"] section > div {
    background: transparent !important;
}

[data-testid="stFileUploader"] button {
    background: #334155 !important;
    color: #ffffff !important;
    border: 1px solid #475569 !important;
}

/* Text area */
[data-testid="stTextArea"] textarea {
    background: #172338 !important;
    color: #f8fafc !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
}

/* Sidebar navigation */
[data-testid="stSidebar"] {
    background: #111a2e !important;
}

/* Top toolbar */
[data-testid="stHeader"] {
    background: #0b1120 !important;
}

/* Form labels */
.stTextArea label,
.stFileUploader label {
    color: #e2e8f0 !important;
    font-weight: 600 !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "research_result" not in st.session_state:
    st.session_state.research_result = None

if "investigation_count" not in st.session_state:
    st.session_state.investigation_count = 0


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.title("🔍 IntelliScope")
    st.caption("AI-Powered Research Intelligence")

    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Overview",
            "New Investigation",
            "Research Reports"
        ]
    )

    st.divider()

    st.caption("SYSTEM STATUS")
    st.success("Application Ready")
    st.caption("Powered by Gemini + Tavily")


# --------------------------------------------------
# OVERVIEW PAGE
# --------------------------------------------------

if page == "Overview":

    st.markdown("""
    <div class="hero">
        <h1>Research Intelligence Workspace</h1>
        <p>
        Investigate complex topics using intelligent agents,
        web research, document analysis and evidence verification.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Workspace Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Specialized Agents</div>
            <div class="metric-value">6</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Investigations This Session</div>
            <div class="metric-value">{}</div>
        </div>
        """.format(st.session_state.investigation_count),
        unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">Research Modes</div>
            <div class="metric-value">2</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Meet the Research Agents")

    agents = [
        ("🎯", "Coordinator Agent", "Plans and coordinates investigations."),
        ("🌐", "Web Research Agent", "Collects online research and evidence."),
        ("📄", "Document Analysis Agent", "Extracts findings from uploaded PDFs."),
        ("🔎", "Evidence Verification Agent", "Evaluates evidence and contradictions."),
        ("📊", "Analysis Agent", "Identifies patterns and implications."),
        ("📝", "Report Generation Agent", "Creates detailed research reports.")
    ]

    for start in range(0, len(agents), 3):
        cols = st.columns(3)

        for col, agent in zip(cols, agents[start:start + 3]):
            with col:
                st.markdown(f"""
                <div class="metric-card">
                    <h3>{agent[0]} {agent[1]}</h3>
                    <p>{agent[2]}</p>
                </div>
                """, unsafe_allow_html=True)

    st.divider()

    if st.button("＋ Start New Investigation", type="primary"):
        st.session_state.selected_page = "New Investigation"
        st.rerun()


# --------------------------------------------------
# NEW INVESTIGATION PAGE
# --------------------------------------------------

elif page == "New Investigation":

    st.title("New Research Investigation")

    st.write(
        "Define your research question and optionally upload "
        "PDF documents for hybrid research."
    )

    st.divider()

    research_question = st.text_area(
        "Research Question",
        placeholder=(
            "Example: What are the opportunities, challenges "
            "and risks of Generative AI in the Indian education system?"
        ),
        height=120
    )

    uploaded_files = st.file_uploader(
        "Upload Research Documents (PDF)",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:
        st.info(f"{len(uploaded_files)} PDF document(s) selected.")

    st.divider()

    if st.button("🚀 Start Investigation", type="primary"):

        if not research_question.strip():
            st.error("Please enter a research question.")

        else:
            pdf_paths = []

            try:
                documents_dir = Path("documents")
                documents_dir.mkdir(exist_ok=True)

                for uploaded_file in uploaded_files or []:
                    file_path = documents_dir / Path(
                        uploaded_file.name
                    ).name

                    file_path.write_bytes(uploaded_file.getvalue())
                    pdf_paths.append(str(file_path))

                with st.spinner(
                    "IntelliScope agents are investigating your topic..."
                ):
                    result = run_research(
                        research_question=research_question,
                        pdf_paths=pdf_paths
                    )

                st.session_state.research_result = result
                st.session_state.investigation_count += 1

                st.success("Research investigation completed!")

            except Exception as error:
                st.error(f"Investigation failed: {error}")

    # DISPLAY GENERATED REPORT

    result = st.session_state.research_result

    if result:
        st.divider()
        st.subheader("Generated Research Report")

        st.markdown(result["final_report"])

        st.download_button(
            label="⬇ Download Research Report",
            data=result["final_report"],
            file_name="IntelliScope_Research_Report.md",
            mime="text/markdown"
        )


# --------------------------------------------------
# RESEARCH REPORTS PAGE
# --------------------------------------------------


# --------------------------------------------------
# RESEARCH REPORTS PAGE
# --------------------------------------------------

elif page == "Research Reports":

    st.title("📚 Research Reports")
    st.caption("Access, read and download your previous investigations.")

    st.divider()

    # Use the project directory instead of the terminal's current directory
    BASE_DIR = Path(__file__).resolve().parent
    reports_dir = BASE_DIR / "reports"

    reports_dir.mkdir(parents=True, exist_ok=True)

    # Find all saved Markdown reports
    report_files = sorted(
        reports_dir.glob("*.md"),
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )

    if not report_files:
        st.info("No research reports found.")

        st.write(
            "Complete a research investigation first. "
            "Your generated report will automatically appear here."
        )

    else:
        st.success(f"{len(report_files)} research report(s) available.")

        report_names = [file.name for file in report_files]

        selected_name = st.selectbox(
            "Select a research report",
            report_names
        )

        selected_report = reports_dir / selected_name

        if selected_report.exists():

            report_content = selected_report.read_text(
                encoding="utf-8"
            )

            st.divider()

            st.subheader("📄 Report Preview")

            with st.container(border=True):
                st.markdown(report_content)

            st.download_button(
                label="⬇ Download Research Report",
                data=report_content,
                file_name=selected_name,
                mime="text/markdown",
                key="download_selected_report"
            )
