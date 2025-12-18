import os
from google import genai
from fastapi import FastAPI, HTTPException
from schemas import APIRequest, APIResponse, MaintenanceResponse

app = FastAPI(title="LandlordAI Inference Engine")

# 1. Initialize Client (New SDK Style)
# Ensure GEMINI_API_KEY is set in your environment
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.post("/triage", response_model=APIResponse)
async def triage_issue(request: APIRequest):
    try:
        # 2. Define System Prompt
        system_instruction = """
        You are an AI Property Manager.
        Analyze the tenant's maintenance request.
        1. Summarize the issue.
        2. Determine urgency.
        3. Suggest DIY fixes if safe.
        4. If not DIY, recommend a handyman and estimate cost.
        Output MUST be strict JSON matching the schema.
        """

        # 3. Call Gemini (New SDK Syntax)
        # We pass 'response_schema' directly in the config
        response = client.models.generate_content(
            model='gemini-2.0-flash',
            contents=request.message,
            config={
                'response_mime_type': 'application/json',
                'response_schema': MaintenanceResponse,
                'system_instruction': system_instruction
            },
        )
        
        # 4. Parse Response (Automatic Pydantic Validation)
        # The new SDK automatically parses the JSON into your Pydantic model here:
        ai_data: MaintenanceResponse = response.parsed

        # 5. Generate User Message logic
        if ai_data.triage_logic.is_likely_diy:
            user_msg = (
                f"I understand: {ai_data.ticket_metadata.tenant_input_summary}. "
                f"This seems like something you can try to fix: {ai_data.triage_logic.diy_suggestions[0]}"
            )
        else:
            escalation = ai_data.escalation_details
            user_msg = (
                f"I've ticketed this for a {escalation.recommended_handyman}. "
                f"Estimated cost: {escalation.estimated_cost_range_usd}."
            )

        # 6. Return with Routing IDs
        return APIResponse(
            user_id=request.user_id,
            context_id=request.context_id,
            user_display_message=user_msg,
            structured_data=ai_data
        )

    except Exception as e:
        # This will catch API errors or Validation errors
        raise HTTPException(status_code=500, detail=str(e))