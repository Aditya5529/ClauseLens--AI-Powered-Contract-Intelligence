from sqlalchemy import Column, String, Integer, DateTime, JSON, Text
from sqlalchemy.sql import func
from app.database import Base
import uuid

class Analysis(Base):
    __tablename__ = "analyses"

    id = Column(String, primary_key=True, index=True, default=lambda: str(uuid.uuid4()))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    role = Column(String, nullable=False)
    contract_text = Column(Text, nullable=False) # Store original text (could be large)
    
    # JSON columns for structured results
    summary = Column(Text, nullable=True) # From Extractor or specific summary agent
    scores = Column(JSON, nullable=True)
    obligations = Column(JSON, nullable=True)
    risks = Column(JSON, nullable=True)
    negotiation_pack = Column(JSON, nullable=True)
    missing_clauses = Column(JSON, nullable=True)
    key_dates = Column(JSON, nullable=True)
    
    # Metadata
    contract_type_guess = Column(String, nullable=True)
    parties = Column(JSON, nullable=True)
