# ✈️ TravelBot – AI Assistant for Trip Planning

## 📌 Project Description

TravelBot is a Streamlit-based AI application that helps users plan trips using an intelligent assistant powered by Google Gemini and LangGraph.

The application can:
- chat with users about travel plans
- build travel itineraries (cities, activities, duration)
- estimate travel budget
- provide information about cities using Wikipedia
- use AI tools through a LangGraph agent

---

## 🧠 Chosen Variant / Domain

AI Travel Planning Assistant

The project focuses on simplifying travel planning by combining:
- Large Language Models (Google Gemini)
- Tool-based AI agents (LangGraph)
- Interactive UI (Streamlit)

---

## 🚀 Features

### 💬 Chat Mode
- General conversation with AI
- Travel advice and suggestions
- No tool usage

### 🤖 Travel Agent Mode
- Adds destinations to itinerary
- Uses tools (LangGraph agent):
  - add_stop() – add city to route
  - show_itinerary() – display route
  - estimate_budget() – calculate travel cost
  - wikipedia_search() – get city information

### 🗺️ Itinerary System
- Stores list of destinations
- Displays table of planned trip
- Tracks number of days per city

### 💰 Budget Calculator
- Calculates total trip cost based on:
  - number of days
  - daily budget

### 📊 Statistics
- Message counter
- Approximate token estimation

---

## 🧱 Project Structure

travelbot/
│
├── .streamlit/
│   └── secrets.toml
│
├── app.py
├── agent.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

---

## ⚙️ Installation & Setup

### 1. Create virtual environment
python -m venv venv

### 2. Activate environment

Windows (PowerShell):
.\venv\Scripts\Activate.ps1

Git Bash:
source venv/Scripts/activate

### 3. Install dependencies
pip install -r requirements.txt

---

## 🔑 Environment Variables

Create a .env file:

GOOGLE_API_KEY=your_google_api_key_here

---

## ▶️ Run Application

streamlit run app.py

Then open:
http://localhost:8501

---

## 🧪 Example Usage

### 💬 Chat mode:
- Help me plan a trip to Italy
- What is Paris known for?

### 🤖 Agent mode:
- Add Rome for 3 days
- Show my itinerary
- Calculate budget for 5 days at 100€ per day
- Tell me about Barcelona

---

## 🧩 Implemented Tools

- add_stop(city, activity, days)
- show_itinerary()
- estimate_budget(days, daily_budget)
- wikipedia_search(city)

---

## 🖼️ Screenshots
In this photos English is used but you can use Ukranian as well

⚠️ Note: Some assistant responses are very long and may not be fully visible on screenshots.
To view the full response, please run the application and expand the chat messages directly in the interface.

## 📌 Example Dialogues

### 1. Normal Chat
User: Help me plan a trip to Italy  
Bot: asks questions and gives suggestions
![alt text](image.png)


### 2. Agent Usage
User: Add Paris for 3 days  
Bot: adds city to itinerary
![alt text](image-1.png)
![alt text](image-2.png)

### 3. Budget Calculation
User: 5 days, 100€ per day  
Bot: returns total cost
![alt text](image-3.png)

### 4. Wikipedia Tool
User: Tell me about Rome  
Bot: returns short summary
![alt text](image-4.png)

### 5. Multi-city planning
User: Plan a 10-day Europe trip  
Bot: suggests itinerary
![alt text](image-5.png)

---

## 📊 Technologies Used

- Streamlit
- LangChain
- LangGraph
- Google Gemini (ChatGoogleGenerativeAI)
- Wikipedia API
- Python-dotenv
- Pandas

---

## 👨‍💻 Author

AI Travel Assistant project for educational purposes.

---

## 📌 Notes

- The project uses a ReAct-style agent architecture.
- Tools are executed dynamically via LangGraph.
- State is stored temporarily in session memory.

---

## ✅ Status

✔ Working Streamlit UI  
✔ AI chat mode  
✔ Agent with tools  
✔ Itinerary system  
✔ Budget calculation