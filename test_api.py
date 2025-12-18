import requests
import json
import time

# TOGGLE THIS: "http://127.0.0.1:8000/triage" for local, or your Render URL
API_URL = "http://127.0.0.1:8000/triage"

# Scenario: Two different users, each with their own unique context
test_payloads = [
    # USER 1: Bob (Plumbing Issue)
    {
        "user_id": "user_bob_001",
        "context_id": "ctx_bob_toilet_overflow", 
        "message": "URGENT! My toilet is overflowing onto the floor and won't stop running!"
    },
    
    # USER 2: Charlie (Noise/Structure Issue)
    {
        "user_id": "user_charlie_999",
        "context_id": "ctx_charlie_ceiling_noise", 
        "message": "I hear a weird scratching sound in the attic above my bed. I think it might be raccoons."
    }
]

def run_tests():
    print(f"🚀 Starting Multi-User Routing Test against {API_URL}...\n")
    results = []
    
    for i, payload in enumerate(test_payloads):
        user_name = payload['user_id'].split('_')[1].capitalize() # Extract "Bob" or "Charlie"
        print(f"--- Test Case {i+1}: {user_name} ---")
        print(f"📥 Input: [{payload['context_id']}] \"{payload['message']}\"")
        
        try:
            start_time = time.time()
            response = requests.post(API_URL, json=payload)
            response.raise_for_status()
            data = response.json()
            latency = round((time.time() - start_time) * 1000, 2)
            
            # --- VERIFICATION STEP ---
            # We strictly check if the API returned the SAME IDs we sent.
            if data['user_id'] != payload['user_id']:
                print(f"❌ ID MISMATCH: Expected {payload['user_id']}, got {data['user_id']}")
            elif data['context_id'] != payload['context_id']:
                print(f"❌ CONTEXT MISMATCH: Expected {payload['context_id']}, got {data['context_id']}")
            else:
                print(f"✅ Routing Validated: Response routed correctly to {data['user_id']}")
            
            # Display the AI's logic
            print(f"⏱️  Latency: {latency}ms")
            print(f"🤖 AI Reply: \"{data['user_display_message']}\"")
            print(f"🔧 Handyman Rec: {data['structured_data']['escalation_details']['recommended_handyman'] if data['structured_data']['escalation_details'] else 'None (DIY)'}")
            print("\n")
            
            results.append(data)
            
        except Exception as e:
            print(f"❌ Error: {e}\n")

    # Save full details to file for inspection
    with open("test_results_multi_user.json", "w") as f:
        json.dump(results, f, indent=2)
    print("📝 Full JSON response saved to 'test_results_multi_user.json'")

if __name__ == "__main__":
    run_tests()