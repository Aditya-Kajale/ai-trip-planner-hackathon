🤖 AI Trip Planner

An AI-powered travel planner that delivers personalized and conversational trip experiences using Generative AI and Google Cloud.

🚀 What This Project Does

This application allows users to plan trips through natural conversation instead of filling static forms.

<p align="center">
  <a href="https://drive.google.com/file/d/1eo9XwYDR2t3YUUEEoY-XYEZ_Gf24cfBx/view" target="_blank" 
     style="text-decoration:none;">
    <span style="padding:10px 20px; background-color:#0d1117; color:#ffffff; border:1px solid #30363d; border-radius:6px;">
      🎥 Watch Live Demo
    </span>
  </a>
</p>

Users can:

Chat with an AI to plan trips
Get personalized recommendations (places, hotels, activities)
Receive real-time, dynamic responses
Explore suggestions visually with an interactive UI
✨ Key Features
🧠 Conversational AI
Multi-turn chat system powered by Gemini for natural interaction
🔍 Smart Recommendations
Context-aware suggestions using semantic search (Vertex AI)
🛠️ Tool-Based AI
AI dynamically calls backend functions to fetch relevant data
⚡ Streaming Responses
Responses are streamed in real-time for better UX
🗺️ Interactive UI
Dynamic cards for results
Map-based visualization
Cost tracking for trips
☁️ Serverless Architecture
Fully deployed using scalable Google Cloud services
🛠️ Tech Stack
Frontend: Flask, HTML, CSS, JavaScript
Backend: Python, Flask
AI/ML: Gemini (Vertex AI), Vertex AI Search
Cloud: Google Cloud Run, Cloud Functions
Other: REST APIs, IAM
⚙️ How It Works (Process)
User enters a query (e.g., Plan a trip to Goa)
Flask UI sends request to backend server
Backend sends prompt to Gemini AI
AI decides:
Generate response directly OR
Call a tool (e.g., fetch travel options)
Tool fetches data from Vertex AI Search
AI combines results and generates final response
Response is streamed back to the user
🏗️ Architecture Overview

User → UI (Flask) → Backend → Gemini AI
→ Tool Functions → Vertex AI Search → Response

💡 What I Learned
Designing AI-driven applications with tool calling
Building scalable serverless systems using Google Cloud
Improving user experience with streaming responses
Structuring clean backend APIs for AI workflows
Handling real-world system design (latency, scaling, reliability)
🔧 Challenges Faced
Managing multi-step AI workflows
Ensuring relevant and accurate recommendations
Designing a smooth conversational UX
Handling integration between AI + backend tools
🔮 Future Improvements
📅 Generate structured day-by-day itineraries
🗺️ Auto-update map with AI suggestions
💳 Add payment integration (Stripe/Razorpay)
🗄️ Store user trips using a database (Firestore)
📊 Improve personalization with user history
⚙️ Setup (Local)
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt

gcloud auth application-default login

python ui.py
👤 Author

Aditya Kajale

⭐ Final Note

This project reflects my interest in building real-world AI systems, combining backend engineering, cloud infrastructure, and user-focused design.

🔥 Why this version works:
Explains what + how + impact
Shows engineering thinking (important for FAANG)
Highlights learning & challenges (very underrated but powerful)
