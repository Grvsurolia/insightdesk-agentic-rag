from typing import List, Optional, Literal
from pydantic import BaseModel, Field


class ProcessRequest(BaseModel):
    query: str = Field(...)


class IntentClassification(BaseModel):
    intent: Literal[
        "how_to",
        "billing",
        "account",
        "bug",
        "complaint"
    ]
    urgency: Literal[
        "low",
        "medium",
        "high"
    ]
    confidence: float
    needs_human: bool


class RetrievedDocument(BaseModel):
    document_id: str
    source: str
    content: str
    score: float


class RetrievalResult(BaseModel):
    query: str
    documents: List[RetrievedDocument]


class AnswerResponse(BaseModel):
    answer: str
    citations: List[str]


class CriticReview(BaseModel):
    grounded: bool
    confidence: float
    contains_pii: bool
    hallucination_detected: bool
    escalate: bool


class EscalationPackage(BaseModel):
    ticket_id: str
    customer_query: str
    reason: str
    summary: str
    recommended_action: str


class AccountStatus(BaseModel):
    account_id: str
    plan: str
    status: str


class SubscriptionInfo(BaseModel):
    account_id: str
    renewal_date: str
    auto_renew: bool


class SupportTicket(BaseModel):
    ticket_id: str
    status: str
    created_at: str


class ProcessResponse(BaseModel):
    status: Literal["answered", "escalated"]
    answer: Optional[str] = None
    citations: List[str] = []
    escalation: Optional[EscalationPackage] = None


class AgentState(BaseModel):
    query: str

    intent: Optional[IntentClassification] = None
    retrieval: Optional[RetrievalResult] = None
    answer: Optional[AnswerResponse] = None
    critic: Optional[CriticReview] = None
    escalation: Optional[EscalationPackage] = None