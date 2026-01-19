from enum import Enum
from typing import List, Optional, Dict, Literal
from pydantic import BaseModel, Field, constr

# -------------------------------------------------------------------------
# Enums
# -------------------------------------------------------------------------

class ContractRole(str, Enum):
    BUYER = "buyer"
    SELLER = "seller"
    LANDLORD = "landlord"
    TENANT = "tenant"
    EMPLOYER = "employer"
    EMPLOYEE = "employee"
    CUSTOMER = "customer"
    VENDOR = "vendor"

class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class RiskCategory(str, Enum):
    PAYMENT = "payment"
    TERMINATION = "termination"
    LIABILITY = "liability"
    INDEMNITY = "indemnity"
    IP = "ip"
    CONFIDENTIALITY = "confidentiality"
    PRIVACY = "privacy"
    SECURITY = "security"
    SLA = "sla"
    COMPLIANCE = "compliance"
    JURISDICTION = "jurisdiction"
    ASSIGNMENT = "assignment"
    FORCE_MAJEURE = "force_majeure"
    WARRANTIES = "warranties"
    DISPUTE_RESOLUTION = "dispute_resolution"
    OTHER = "other"

class OwnerSide(str, Enum):
    US = "us"
    THEM = "them"
    BOTH = "both"
    UNKNOWN = "unknown"

# -------------------------------------------------------------------------
# Base Models
# -------------------------------------------------------------------------

class ClauseReference(BaseModel):
    label: str = Field(..., max_length=40, description="Section number or heading")
    excerpt: str = Field(..., max_length=280, description="Short text excerpt from the clause")
    confidence: float = Field(..., ge=0, le=1, description="Confidence score 0.0-1.0")

class Party(BaseModel):
    name: str = Field(..., max_length=80)
    side: OwnerSide

# -------------------------------------------------------------------------
# Extractor Output
# -------------------------------------------------------------------------

class ExtractedContract(BaseModel):
    role: ContractRole
    contract_type_guess: Literal["msa", "sla", "lease", "employment", "vendor", "nda", "other"]
    parties: List[Party] = Field(default_factory=list, max_length=10)
    headings: List[str] = Field(default_factory=list, max_length=40) # Each max 60 char validation handled in agent or generic validator
    key_snippets: List[ClauseReference] = Field(default_factory=list, max_length=25)

# -------------------------------------------------------------------------
# Obligation Output
# -------------------------------------------------------------------------

class Obligation(BaseModel):
    id: str = Field(..., pattern=r"^obl_\d+$")
    owner_side: OwnerSide
    action: str = Field(..., max_length=220)
    due_date: Optional[str] = Field(None, description="ISO Date YYYY-MM-DD or null")
    trigger_event: Optional[str] = Field(None, max_length=120)
    dependencies: List[str] = Field(default_factory=list, max_length=6)
    evidence_required: Optional[str] = Field(None, max_length=140)
    clause_ref: ClauseReference

class ObligationsOutput(BaseModel):
    obligations: List[Obligation] = Field(default_factory=list, max_length=18)

# -------------------------------------------------------------------------
# Risk Output
# -------------------------------------------------------------------------

class RiskFlag(BaseModel):
    id: str = Field(..., pattern=r"^risk_\d+$")
    category: RiskCategory
    severity: Severity
    description: str = Field(..., max_length=160)
    rationale: str = Field(..., max_length=300)
    clause_ref: ClauseReference
    negotiation_suggestion: Optional[str] = Field(None, max_length=220)

class Scores(BaseModel):
    overall: int = Field(..., ge=0, le=100)
    by_category: Dict[RiskCategory, int]

class RiskOutput(BaseModel):
    role: ContractRole
    scores: Scores
    risks: List[RiskFlag] = Field(default_factory=list, max_length=14)
    missing_clauses: List[RiskCategory] = Field(default_factory=list, max_length=12)

# -------------------------------------------------------------------------
# Negotiation Output
# -------------------------------------------------------------------------

class NegotiationItem(BaseModel):
    issue: str = Field(..., max_length=180)
    ask: str = Field(..., max_length=220)
    fallback: str = Field(..., max_length=220)
    walk_away: str = Field(..., max_length=220)
    clause_ref: ClauseReference

class NegotiationPack(BaseModel):
    items: List[NegotiationItem] = Field(default_factory=list, max_length=10)
    negotiation_email_draft: str = Field(..., max_length=2200)

# -------------------------------------------------------------------------
# End-to-End Analysis Result
# -------------------------------------------------------------------------

class AnalysisResult(BaseModel):
    id: Optional[str] = None # Added for UI navigation
    summary: str = Field(..., max_length=350)
    role: ContractRole
    scores: Scores
    obligations: List[Obligation]
    risks: List[RiskFlag]
    negotiation_pack: Optional[NegotiationPack] = None
    missing_clauses: List[RiskCategory]
    key_dates: List[Dict] = Field(default_factory=list) # Optional extra

# -------------------------------------------------------------------------
# Compare Output
# -------------------------------------------------------------------------

class CompareChange(BaseModel):
    change_type: Literal["added", "removed", "modified"]
    summary: str = Field(..., max_length=220)
    clause_ref: ClauseReference
    severity_delta: Optional[int] = Field(None, ge=-2, le=2)

class CompareResult(BaseModel):
    summary: str = Field(..., max_length=350)
    role: ContractRole
    changed_obligations: List[CompareChange] = Field(default_factory=list, max_length=12)
    changed_risks: List[CompareChange] = Field(default_factory=list, max_length=12)
    added_clauses: List[str] = Field(default_factory=list, max_length=12)
    removed_clauses: List[str] = Field(default_factory=list, max_length=12)

# -------------------------------------------------------------------------
# Q&A Output
# -------------------------------------------------------------------------

class QAResult(BaseModel):
    question: str = Field(..., max_length=240)
    answer_found: bool
    answer: str = Field(..., max_length=600)
    clause_ref: Optional[ClauseReference] = None
