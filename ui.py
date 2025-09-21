from flask import Flask, render_template, request, jsonify
import requests
import random
import re
import json

app = Flask(__name__)

# Backend API URL from the Streamlit app
BACKEND_URL = "https://trip-planner-mcp-server-96251359436.asia-south1.run.app/chat" 

# Simple dictionary to map locations to coordinates for the map.
LOCATION_COORDINATES = {
    "goa": [15.2993, 74.1240],
    "mumbai": [19.0760, 72.8777],
    "jaipur": [26.9124, 75.7873],
    "udaipur": [24.5854, 73.7125],
    "kerala": [10.8505, 76.2711],
}

@app.route('/')
def index():
    """Render the main page of the application."""
    # Define a list of personas for the user profile block
    personas = [
        {"name": "Adventure Alex", "description": "Active, moderate budget. Seeks off-the-beaten-path hikes, local sports, and authentic street food. Prefers real-world action over museums.", "icon": "⛰️"},
        {"name": "Relaxing Riya", "description": "High-budget, tranquil traveler. Enjoys serene beaches, spas, and fine dining. Avoids crowds for a luxurious, well-planned escape.", "icon": "🧘"},
        {"name": "Culture Vulture Chris", "description": "Immersive and historical. Passionate about museums, historical sites, and local cooking classes. Values educational experiences.", "icon": "🏛️"},
        {"name": "Budget Backpacker Ben", "description": "Social, spontaneous, and on a tight budget. Stays in hostels, loves free tours, and thrives on meeting new people.", "icon": "🎒"},
        {"name": "Family Fun Fiona", "description": "Safety and fun for all ages. Plans around theme parks, resorts, and kid-friendly activities for a stress-free vacation.", "icon": "👨‍👩‍👧‍👦"},
        {"name": "Luxury Leo", "description": "Top-tier, exclusive experiences. Expects five-star hotels, private tours, and Michelin-starred dining without compromise.", "icon": "💎"}
    ]
    # Select a random persona for demonstration
    selected_persona = random.choice(personas)
    
    # Pass initial data to the template
    return render_template('index.html', persona=selected_persona)

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages and stream responses from the backend API."""
    data = request.json
    user_prompt = data.get('prompt')
    chat_history = data.get('history', [])

    payload = {"prompt": user_prompt, "history": chat_history}

    def generate():
        """Generator function to stream content from the backend."""
        try:
            with requests.post(BACKEND_URL, json=payload, stream=True) as response:
                response.raise_for_status()
                for chunk in response.iter_content(chunk_size=1024, decode_unicode=True):
                    if chunk:
                        yield chunk
        except requests.exceptions.RequestException as e:
            yield "Sorry, I couldn't connect to the planning service. Please try again."

    # Return the streamed response
    return app.response_class(generate(), mimetype='text/plain')

if __name__ == '__main__':
    app.run(debug=True)
