# Example Data (Simulating raw output from the LLM)
llm_raw_output = {
  "ticket_metadata": {
    "tenant_input_summary": "Tenant reports flickering light fixture in bedroom affecting workspace.",
    "category": "Electrical",
    "urgency_level": "Medium",
    "safety_hazard": false
  },
  "triage_logic": {
    "is_likely_diy": true,
    "diy_suggestions": [
      "Ensure the light bulb is screwed in tightly.",
      "Check if the bulb type is compatible with the dimmer switch.",
      "Replace the bulb with a new one."
    ]
  },
  "escalation_details": {
    "recommended_handyman": "Electrician",
    "job_description": "Diagnose flickering light fixture. Potential loose neutral wire.",
    "estimated_cost_range": {
      "currency": "USD",
      "min_cost": 100,
      "max_cost": 200
    },
    "estimated_duration": "1 hour"
  }
}

# 1. Validate and Parse
try:
    ticket = MaintenanceResponse(**llm_raw_output)
    print("Validation Successful!")
    print(f"Assign to: {ticket.escalation_details.recommended_handyman.value}")
    print(f"Max Cost: ${ticket.escalation_details.estimated_cost_range.max_cost}")
except Exception as e:
    print(f"❌ Validation Failed: {e}")