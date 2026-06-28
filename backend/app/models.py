import uuid
from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import datetime


class BusinessProfile(BaseModel):
    business_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    industry: Optional[str] = None
    stage: Optional[str] = None
    monthly_revenue: Optional[float] = None
    marketing_budget: Optional[float] = None
    goal: Optional[str] = None
    competitor: Optional[str] = None


class MemoryItem(BaseModel):
    id: str
    title: str
    description: str
    timestamp: datetime
    tags: List[str] = Field(default_factory=list)


class ChatRequest(BaseModel):
    question: str
    business_id: Optional[str] = None


class ChatResponse(BaseModel):
    analysis: str
    recommendations: str
    expected_impact: Optional[str] = None
    next_action: Optional[str] = None


class DashboardResponse(BaseModel):
    business_name: Optional[str]
    goal: Optional[str]
    monthly_revenue: Optional[float]
    marketing_budget: Optional[float]
    memory_count: int
    last_recommendation: Optional[str]
