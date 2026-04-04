🤖 AI Trip Planner

An AI-powered travel planner that provides personalized, conversational trip planning using Google Cloud and Generative AI.

🚀 Features
🧠 Conversational AI – Chat-based trip planning using Gemini
🔍 Smart Recommendations – Context-aware suggestions for travel, hotels, and activities
🛠️ Tool Integration – Fetches real-time travel data when needed
⚡ Real-time Responses – Streaming AI replies for better user experience
🗺️ Interactive UI – Dynamic frontend with maps, cards, and cost tracking
☁️ Serverless Architecture – Scalable deployment using Google Cloud
🛠️ Tech Stack
Frontend: Flask, HTML, CSS, JavaScript
Backend: Python, Flask
AI/ML: Gemini (Vertex AI), Vertex AI Search
Cloud: Google Cloud Run, Cloud Functions
Other: IAM, APIs
🏗️ Architecture (Simplified)

User → Flask UI → Backend Server → Gemini AI
→ (Optional Tool Calls) → Vertex AI Search → Response

⚙️ Setup (Local)
# Clone repo
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

# Create virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -r server/requirements.txt

# Authenticate Google Cloud
gcloud auth application-default login

# Run app
python ui.py
☁️ Deployment
Frontend & Backend: Google Cloud Run
Functions: Google Cloud Functions
Fully serverless → scalable & cost-efficient
🔮 Future Improvements
Day-by-day itinerary generation
Live map integration
Payment gateway integration
User data storage (Firestore)
👤 Author

Aditya Kajale

✅ Why this version is better:
Clean & skimmable (recruiters love this)
No unnecessary complexity
Still shows AI + system design + cloud skills
