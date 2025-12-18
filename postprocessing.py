from pydantic import BaseModel, Field, conlist
from typing import List, Optional
from enum import Enum

# Enums help restrict the LLM to specific categories/values you can map to your DB
class UrgencyLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    EMERGENCY = "Emergency"

class HandymanType(str, Enum):
    PLUMBER = "Plumber"
    ELECTRICIAN = "Electrician"
    HVAC_TECH = "HVAC Technician"
    APPLIANCE_TECH = "Appliance Technician"
    GENERAL_HANDYMAN = "General Handyman"
    LOCKSMITH = "Locksmith"
    PEST_CONTROL = "Pest Control"

class Currency(str, Enum):
    USD = "USD"
    CAD = "CAD"
    EUR = "EUR"

# --- Nested Models ---

class TicketMetadata(BaseModel):
    tenant_input_summary: str = Field(
        ..., 
        description="A concise summary of the issue to verify understanding with the tenant."
    )
    category: str = Field(..., description="The general category (e.g., Electrical, Plumbing).")
    urgency_level: UrgencyLevel
    safety_hazard: bool = Field(
        ..., 
        description="True if the issue poses immediate danger (fire, gas, flood)."
    )

class TriageLogic(BaseModel):
    is_likely_diy: bool = Field(
        ..., 
        description="Whether a non-expert tenant could reasonably try to fix this first."
    )
    diy_suggestions: List[str] = Field(
        ..., 
        description="List of safe, step-by-step actions the tenant can take."
    )

class CostRange(BaseModel):
    currency: Currency = Currency.USD
    min_cost: float
    max_cost: float

class EscalationDetails(BaseModel):
    recommended_handyman: HandymanType
    job_description: str = Field(
        ..., 
        description="Technical description of the job for the handyman."
    )
    estimated_cost_range: CostRange
    estimated_duration: str = Field(..., description="e.g., '1 hour', '2-4 hours'")

# --- Main Output Model ---

class MaintenanceResponse(BaseModel):
    ticket_metadata: TicketMetadata
    triage_logic: TriageLogic
    escalation_details: Optional[EscalationDetails] = Field(
        None, 
        description="Only populated if the issue is NOT strictly DIY or if DIY fails."
    )

    # Optional: Helper to dump to JSON for your frontend
    def to_frontend_json(self):
        return self.model_dump_json(indent=2)