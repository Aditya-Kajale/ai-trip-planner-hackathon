import os
import json
import requests
from flask import Flask, request, jsonify, Response, stream_with_context

# === Config ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROMPT_PATH = os.path.join(BASE_DIR, 'prompt.txt')
EVENTS_PATH = os.path.join(BASE_DIR, 'disruption_events.jsonl')

app = Flask(__name__)

# === Local AI Mock Logic ===
# Instead of Vertex AI, we use a simple rule-based engine for demonstration.

def get_local_realtime_conditions(location):
    """Local implementation of tool 1: get_realtime_conditions"""
    loc = location.lower()
    events = []
    try:
        if os.path.exists(EVENTS_PATH):
            with open(EVENTS_PATH, 'r') as f:
                for line in f:
                    data = json.loads(line)
                    if data.get('city', '').lower() == loc:
                        events = data.get('events', [])
                        break
    except Exception as e:
        print(f"Error reading local events: {e}")
        
    if not events:
        events = [{"detail": "Normal conditions, expect moderate traffic."}]
        
    return {
        "location": location,
        "temperature_celsius": 28,
        "condition": "Partly Cloudy",
        "humidity_percent": 65,
        "wind_speed_kph": 12,
        "events": events
    }

def local_find_options(query):
    """Local implementation of tool 2: find_options"""
    query_lower = query.lower()
    dummy_results = [
        {"name": "Luxury Oceanfront Resort", "type": "hotel", "description": "Beautiful 5-star beachfront property.", "price": "$250/night", "rating": "4.8"},
        {"name": "City Center AirBnb", "type": "hotel", "description": "Cozy apartment in the heart of the city.", "price": "$80/night", "rating": "4.5"},
        {"name": "Heritage Palace Hotel", "type": "hotel", "description": "Classic architecture with modern amenities.", "price": "$180/night", "rating": "4.7"},
        {"name": "Air India Flight 101", "type": "flight", "description": "Direct flight, economy class.", "price": "$120", "rating": "N/A"},
        {"name": "Indigo Flight 6E-202", "type": "flight", "description": "Fast-track boarding, economy+ class.", "price": "$110", "rating": "N/A"},
        {"name": "Mountain Trekking Adventure", "type": "activity", "description": "Guided half-day hike with scenic views.", "price": "$40", "rating": "4.9"},
        {"name": "Historical City Tour", "type": "activity", "description": "Full-day tour of major landmarks and museums.", "price": "$30", "rating": "4.6"},
        {"name": "Sunset Boat Cruise", "type": "activity", "description": "Evening cruise with light dinner.", "price": "$50", "rating": "4.8"}
    ]
    # Basic keyword matching
    results = [item for item in dummy_results if item['type'].lower() in query_lower or item['name'].lower() in query_lower]
    if not results:
        results = dummy_results[:3] # Fallback
    return results

def process_local_ai(prompt, history):
    """Processes the prompt using local rules, tool mockups, and conversation history."""
    prompt_lower = prompt.lower()
    
    # 0. Context Recovery: Find the last mentioned city in history
    cities = ["goa", "mumbai", "jaipur", "delhi", "udaipur", "kerala"]
    context_city = None
    for msg in reversed(history):
        content = msg.get("content", "").lower()
        found = next((city for city in cities if city in content), None)
        if found:
            context_city = found
            break

    found_city = next((city for city in cities if city in prompt_lower), None)
    target_city = found_city or context_city or "Goa"
    
    # 1. Weather/Disruption Queries
    if any(k in prompt_lower for k in ["weather", "condition", "traffic", "disrupt", "rain", "temperature"]):
        conditions = get_local_realtime_conditions(target_city)
        response = f"Current conditions in {target_city.capitalize()}:\n"
        response += f"- Temperature: {conditions['temperature_celsius']}°C, {conditions['condition']}\n"
        response += f"- Humidity: {conditions['humidity_percent']}%, Wind: {conditions['wind_speed_kph']} kph\n"
        response += f"- Alerts: {conditions['events'][0]['detail']}\n"
        return response

    # 2. Search/Options Queries
    if any(k in prompt_lower for k in ["find", "hotel", "flight", "resort", "stay", "book", "price", "activity", "trek", "tour"]):
        options = local_find_options(prompt)
        response = f"Here are some options I found in/around {target_city.capitalize()}:\n"
        for opt in options:
            response += f"- {opt['name']} ({opt['type']}): {opt['description']} | Price: {opt['price']} | Rating: {opt['rating']}\n"
        return response

    # 3. Itinerary/Planning Queries
    if any(k in prompt_lower for k in ["plan", "itinerary", "day", "guide", "trip"]):
        response = f"Sure! Here's a suggested 3-day itinerary for {target_city.capitalize()}:\n\n"
        response += "Day 1: Arrival and local market exploration. Check in at a local resort.\n"
        response += "Day 2: Full-day city tour visiting major historical landmarks and museums.\n"
        response += "Day 3: Relaxing morning followed by an evening boat cruise or trek, before departure.\n\n"
        response += f"Would you like me to find some hotels or flights for {target_city.capitalize()}?"
        return response

    # 4. Default friendly response
    return f"I'm your local TripBot! I'm currently focused on {target_city.capitalize()} (or you can ask about Mumbai, Jaipur, etc.). I can help you find hotels, flights, or check local conditions. What's on your mind?"

# === Flask API Route ===

@app.route('/chat', methods=['POST'])
def chat_handler():
    """Handles chat requests with a local mock AI."""
    data = request.get_json()
    if not data or "prompt" not in data:
        return jsonify({"error": "Bad Request: JSON body with 'prompt' key is required."}), 400

    prompt = data["prompt"]
    history = data.get("history", [])

    def generate_response():
        """Simulates a streaming response from the local AI."""
        try:
            full_response = process_local_ai(prompt, history)
            # Break the response into chunks to simulate streaming
            words = full_response.split(' ')
            for i in range(len(words)):
                yield words[i] + (' ' if i < len(words) - 1 else '')
        except Exception as e:
            print(f"Error in local processing: {e}")
            yield "I'm sorry, I encountered a local error while processing your request."

    return Response(stream_with_context(generate_response()), mimetype='text/plain')

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
