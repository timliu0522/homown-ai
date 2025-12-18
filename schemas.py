# schemas.py
from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum

# --- (Keep your existing Enums: UrgencyLevel, HandymanType here) ---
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
    OTHER = "Other"

# --- (Keep existing Nested Models: TicketMetadata, TriageLogic, etc.) ---
class TicketMetadata(BaseModel):
    tenant_input_summary: str
    category: str
    urgency_level: UrgencyLevel
    safety_hazard: bool

class TriageLogic(BaseModel):
    is_likely_diy: bool
    diy_suggestions: List[str]

class EscalationDetails(BaseModel):
    recommended_handyman: HandymanType
    job_description: str
    estimated_cost_range_usd: str
    estimated_duration: str

class MaintenanceResponse(BaseModel):
    ticket_metadata: TicketMetadata
    triage_logic: TriageLogic
    escalation_details: Optional[EscalationDetails] = None

# === NEW: UPDATED INPUT/OUTPUT MODELS ===

class APIRequest(BaseModel):
    user_id: str = Field(..., description="Unique ID of the tenant")
    context_id: str = Field(..., description="Unique ID for this specific chat channel/thread")
    message: str = Field(..., description="The user's latest input")

class APIResponse(BaseModel):
    user_id: str
    context_id: str
    user_display_message: str
    structured_data: MaintenanceResponse