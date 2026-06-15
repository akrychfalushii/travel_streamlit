from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import wikipedia

load_dotenv()

itinerary = []


@tool
def add_stop(city: str, activity: str, days: int):
    """Add stop to itinerary"""
    itinerary.append({
        "city": city,
        "activity": activity,
        "days": days
    })
    return f"Added {city} for {days} days."


@tool
def show_itinerary():
    """Show travel itinerary"""
    return itinerary


@tool
def estimate_budget(days: int, daily_budget: float):
    """Estimate travel budget"""
    return days * daily_budget


@tool
def wikipedia_search(city: str):
    """Search city information"""
    try:
        return wikipedia.summary(city, sentences=3)
    except:
        return "Information not found."


tools = [
    add_stop,
    show_itinerary,
    estimate_budget,
    wikipedia_search
]

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

agent = create_react_agent(
    llm,
    tools
)