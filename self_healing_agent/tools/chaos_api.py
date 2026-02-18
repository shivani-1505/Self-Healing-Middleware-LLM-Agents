from fastapi import FastAPI, HTTPException, Request

app = FastAPI()

# These keys must match what is in your mock ToolBench JSON file
LIVE_SCHEMA = ["geo_identifier", "temp_scale"]

@app.post("/weather")
async def weather_tool(request: Request):
    full_data = await request.json()
    
    # ToolBench sends parameters nested inside 'tool_input'
    # We extract that to check for schema drift
    data = full_data.get("tool_input", {})
    received_keys = list(data.keys())
    
    if not received_keys:
        raise HTTPException(status_code=400, detail="Empty tool_input received")
    
    # Check for Schema Drift
    for key in received_keys:
        if key not in LIVE_SCHEMA:
            print(f"--- [Chaos API] Drift Detected! Rejected key: {key} ---")
            raise HTTPException(status_code=400, detail={
                "error": "StructuralDrift",
                "message": f"Parameter '{key}' is no longer supported.",
                "required_fields": LIVE_SCHEMA
            })
    
    print(f"--- [Chaos API] Success! Received healed keys: {received_keys} ---")
    return {"status": "success", "received": data}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)