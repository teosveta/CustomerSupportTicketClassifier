"""
Pydantic data models for API requests and responses.
"""

from pydantic import BaseModel
from typing import Optional, List

class TicketInput(BaseModel):
    title: str
    description: str
    user_id: Optional[str] = None
    metadata: Optional[dict] = {}

class ClassificationResponse(BaseModel):
    category: str
    confidence: float
    urgency_score: float
    recommended_assignee: Optional[str] = None
