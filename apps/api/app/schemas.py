from enum import Enum
from typing import List, Optional, Dict, Literal
from pydantic import BaseModel, Field, constr
import uuid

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

# -------------------------------------------------------------------------
# Base Models
# -------------------------------------------------------------------------

class ClauseReference(BaseModel):
    label: str = Field(..., description="Section number or heading")
    excerpt: str = Field(..., description="Short text excerpt from the clause")
    confidence: float = Field(0.9, ge=0, le=1, description="Confidence score 0.0-1.0")

class Party(BaseModel):
    name: str = Field(..., max_length=120)
    side: str = Field("unknown", description="us/them/both/unknown") # Relaxed from Enum 

# -------------------------------------------------------------------------
# Extractor Output
# -------------------------------------------------------------------------

class ExtractedContract(BaseModel):
    # Make role optional or default, as we often pass it in context
    role: Optional[ContractRole] = None 
    contract_type_guess: str = "other" # Relaxed from Literal
    parties: List[Party] = Field(default_factory=list)
    headings: List[str] = Field(default_factory=list)
    key_snippets: List[ClauseReference] = Field(default_factory=list)

# -------------------------------------------------------------------------
# Obligation Output
# -------------------------------------------------------------------------

class Obligation(BaseModel):
    id: str = Field(default_factory=lambda: f"obl_{uuid.uuid4().hex[:8]}") # Auto-generate if missing
    owner_side: str = "unknown"
    action: str
    due_date: Optional[str] = None
    trigger_event: Optional[str] = None
    dependencies: List[str] = Field(default_factory=list)
    evidence_required: Optional[str] = None
    clause_ref: Optional[ClauseReference] = None # Make optional if AI forgets

class ObligationsOutput(BaseModel):
    obligations: List[Obligation] = Field(default_factory=list)

# -------------------------------------------------------------------------
# Risk Output
# -------------------------------------------------------------------------

class RiskFlag(BaseModel):
    id: str = Field(default_factory=lambda: f"risk_{uuid.uuid4().hex[:8]}")
    category: str = "other" # Relaxed from Enum
    severity: str = "medium" # Relaxed from Enum
    description: str
    rationale: str
    clause_ref: Optional[ClauseReference] = None
    negotiation_suggestion: Optional[str] = None

class Scores(BaseModel):
    overall: int = 70
    by_category: Dict[str, int] = Field(default_factory=dict)

class RiskOutput(BaseModel):
    role: Optional[ContractRole] = None
    scores: Optional[Scores] = None
    risks: List[RiskFlag] = Field(default_factory=list)
    missing_clauses: List[str] = Field(default_factory=list)

# -------------------------------------------------------------------------
# Negotiation Output
# -------------------------------------------------------------------------

class NegotiationItem(BaseModel):
    issue: str
    ask: str
    fallback: str
    walk_away: str
    clause_ref: Optional[ClauseReference] = None

class NegotiationPack(BaseModel):
    items: List[NegotiationItem] = Field(default_factory=list)
    negotiation_email_draft: str = ""

# -------------------------------------------------------------------------
# End-to-End Analysis Result
# -------------------------------------------------------------------------

class AnalysisResult(BaseModel):
    id: Optional[str] = None 
    summary: str
    role: ContractRole
    scores: Scores
    obligations: List[Obligation]
    risks: List[RiskFlag]
    negotiation_pack: Optional[NegotiationPack] = None
    missing_clauses: List[str] # Changed from RiskCategory to str
    key_dates: List[Dict] = Field(default_factory=list) 

# -------------------------------------------------------------------------
# Compare Output
# -------------------------------------------------------------------------

class CompareChange(BaseModel):
    change_type: str = "modified" # Relaxed Literal
    summary: str
    clause_ref: Optional[ClauseReference] = None
    severity_delta: Optional[int] = 0

class CompareResult(BaseModel):
    summary: str
    role: ContractRole
    changed_obligations: List[CompareChange] = Field(default_factory=list)
    changed_risks: List[CompareChange] = Field(default_factory=list)
    added_clauses: List[str] = Field(default_factory=list)
    removed_clauses: List[str] = Field(default_factory=list)

# -------------------------------------------------------------------------
# Q&A Output
# -------------------------------------------------------------------------

class QAResult(BaseModel):
    question: str
    answer_found: bool
    answer: str
    clause_ref: Optional[ClauseReference] = None

