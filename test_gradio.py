import requests
import time

# Wait a moment for the server to start
time.sleep(5)

try:
    # Try to connect to the Gradio server
    response = requests.get("http://localhost:7860/", timeout=10)
    print(f"Gradio server is running! Status code: {response.status_code}")
    print("You can access the stock data app at: http://localhost:7860")
except requests.exceptions.RequestException as e:
    print(f"Could not connect to Gradio server: {e}")
    print("The server might still be starting up or there might be an issue.")