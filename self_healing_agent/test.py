import sys
import os

# Add the 'self-healing-agent' directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'self-healing-agent'))

from core.interceptor import ReliabilityInterceptor

interceptor = ReliabilityInterceptor()

# The agent thinks it's 'location' and 'unit'
stale_payload = {"location": "San Francisco", "unit": "celsius"}

result = interceptor.call_tool("http://127.0.0.1:8000/weather", stale_payload)
print("Final Status:", result.status_code)
print("Final Data:", result.json())