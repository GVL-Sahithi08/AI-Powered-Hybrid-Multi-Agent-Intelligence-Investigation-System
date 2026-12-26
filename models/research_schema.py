
from typing import Optional, List
from pydantic import BaseModel, Field


class Source(BaseModel):
    """Information about an original research source."""

    source_id: str
    title: str
    url: str
    source_type: Optional[str] = "Unknown"
    search_queries: List[str] = Field(default_factory=list)
    duplicate_count: int = 0


class Evidence(BaseModel):
    """A research claim linked to its supporting source."""

    evidence_id: str
    claim: str
    evidence_type: str = "Unclassified"

    source_id: str
    source_title: str
    source_url: str

    explanation: Optional[str] = None
    excerpt: Optional[str] = None

    document_name: Optional[str] = None
    page_number: Optional[int] = None

    confidence: Optional[str] = "Not assessed"
    verification_status: Optional[str] = "Pending"


class ResearchFindings(BaseModel):
    """Structured findings produced during an investigation."""

    research_question: str

    sources: List[Source] = Field(default_factory=list)
    evidence: List[Evidence] = Field(default_factory=list)

    supporting_findings: List[str] = Field(default_factory=list)
    opposing_findings: List[str] = Field(default_factory=list)
    uncertainties: List[str] = Field(default_factory=list)


class InvestigationResult(BaseModel):
    """Combined output of the IntelliScope investigation."""

    research_question: str

    web_findings: Optional[str] = None
    document_findings: Optional[str] = None
    verification_findings: Optional[str] = None
    analysis_findings: Optional[str] = None
    final_report: Optional[str] = None

    evidence: List[Evidence] = Field(default_factory=list)
    sources: List[Source] = Field(default_factory=list)
