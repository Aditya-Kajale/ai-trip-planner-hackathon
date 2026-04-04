import os
import json
import requests
from flask import Flask, request, jsonify, Response, stream_with_context
import vertexai
from vertexai.generative_models import GenerativeModel, Part, Tool, FunctionDeclaration, Content

# === Config ===
PROJECT_ID = "tour-itinerary-471912"
LOCATION = "asia-south1"
GET_CONDITIONS_URL = "https://asia-south1-tour-itinerary-471912.cloudfunctions.net/get-realtime-conditions"
FIND_OPTIONS_URL = "https://asia-south1-tour-itinerary-471912.cloudfunctions.net/find-options"

# Initialize Flask and Vertex AI
app = Flask(__name__)
vertexai.init(project=PROJECT_ID, location=LOCATION)

# === Gemini Tools ===
# Define the tools the Gemini model can call.

# Tool 1: get_realtime_conditions
get_realtime_conditions_func = FunctionDeclaration(
    name="get_realtime_conditions",
    description="Get a random real-time event that might disrupt a travel plan, like weather, traffic, or crowd alerts.",
    parameters={
        "type": "object",
        "properties": {
            "location": {
                "type": "string",
                "description": "The city name to get weather conditions for, e.g., 'Goa', 'Mumbai', 'Jaipur'."
            }
        },
        "required": ["location"]
    },
)

# Tool 2: find_options
find_options_func = FunctionDeclaration(
    name="find_options",
    description="Search for travel options like hotels, flights, or activities based on a user's query.",
    parameters={
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The natural language search query from the user. For example: 'cheap flights to Goa' or 'family friendly hotels'"
            }
        },
        "required": ["query"]
    },
)

# Package tools into a single object for the model.
travel_tool = Tool(
    function_declarations=[
        get_realtime_conditions_func,
        find_options_func,
    ],
)

# Initialize the Gemini Model with the tool.
model = GenerativeModel("gemini-2.5-flash", tools=[travel_tool])

# === Flask API Route ===

@app.route('/chat', methods=['POST'])
def chat_handler():
    """Handles chat requests with streaming and function calling."""
    data = request.get_json()
    if not data or "prompt" not in data:
        return jsonify({"error": "Bad Request: JSON body with 'prompt' key is required."}), 400

    prompt = data["prompt"]
    history_json = data.get("history", [])

    # Load the system instruction.
    try:
        with open('prompt.txt', 'r', encoding='utf-8') as f:
            system_instruction = f.read()
    except FileNotFoundError:
        print("Error: prompt.txt file not found.")
        system_instruction = "You are a helpful travel assistant."

    # Build the conversation history from JSON data.
    history = []
    if not history_json:
        history.append(Content(role='user', parts=[Part.from_text(system_instruction)]))
        history.append(Content(role='model', parts=[Part.from_text("Understood. I am TripBot. How can I help?")]))
    
    for message in history_json:
        role = message.get("role")
        content = message.get("content")
        if role and content and role in ["user", "model"]:
            history.append(Content(role=role, parts=[Part.from_text(content)]))

    chat = model.start_chat(history=history)

    def generate_response():
        """
        Generator function for streaming responses, handling multi-turn tool calling.
        """
        prompt_with_history = prompt
        
        while True:
            try:
                # Send the prompt to the model
                response = chat.send_message(prompt_with_history)

                # Collect all text and tool parts from the response
                text_parts = []
                tool_calls = []
                for part in response.candidates[0].content.parts:
                    if hasattr(part, 'function_call') and part.function_call:
                        tool_calls.append(part)
                    elif hasattr(part, 'text'):
                        text_parts.append(part)

                # If there are text parts, we're done with tool calls. Stream the text and break the loop.
                if text_parts:
                    for part in text_parts:
                        yield part.text
                    break

                # If there are tool calls, execute them and prepare to send the results back to the model
                if tool_calls:
                    tool_responses = []
                    for part in tool_calls:
                        function_call = part.function_call
                        function_name = function_call.name
                        function_args = function_call.args
                        
                        try:
                            print(f"Executing tool call: {function_name} with args {function_args}")
                            if function_name == "find_options":
                                api_response = requests.post(FIND_OPTIONS_URL, json={"query": function_args['query']})
                            elif function_name == "get_realtime_conditions":
                                # The Cloud Function expects a POST with a JSON body
                                api_response = requests.post(GET_CONDITIONS_URL, json={"location": function_args['location']})
                            else:
                                raise ValueError(f"Unknown function: {function_name}")
                            
                            api_response.raise_for_status()
                            function_response_data = api_response.json()
                            tool_responses.append(Part.from_function_response(name=function_name, response={"content": function_response_data}))
                        except Exception as e:
                            print(f"Error during tool execution: {e}")
                            tool_responses.append(Part.from_function_response(name=function_name, response={"content": {"error": f"An unexpected error occurred: {e}"}}))
                    
                    # Send the tool responses back to the model in the next turn
                    prompt_with_history = tool_responses
                else:
                    # No tool calls and no text? Something went wrong.
                    yield "I'm sorry, I couldn't process that request. Could you please try rephrasing it?"
                    break

            except Exception as e:
                print(f"An error occurred in the streaming loop: {e}")
                yield "I'm sorry, I couldn't process that request. Could you please try rephrasing it?"
                break

    # Return the streaming response.
    return Response(stream_with_context(generate_response()), mimetype='text/plain')

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
