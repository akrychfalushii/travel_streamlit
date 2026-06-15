import streamlit as st
import pandas as pd
import uuid
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

from agent import agent

load_dotenv()

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="TravelBot",
    page_icon="✈️",
    layout="wide"
)

# ---------- HELPERS ----------

def extract_answer(response):
    """Normalize LLM / Agent output"""
    if response is None:
        return ""

    content = getattr(response, "content", response)

    if isinstance(content, list):
        if len(content) > 0 and isinstance(content[0], dict):
            return content[0].get("text", "")
        return str(content[0])

    return str(content)


def extract_text(content):
    """Safe text extractor for stats"""
    if isinstance(content, list):
        if len(content) > 0 and isinstance(content[0], dict):
            return content[0].get("text", "")
        return str(content[0])
    return str(content)


# ---------- CSS ----------
st.markdown("""
<style>
.main {
    background-color:#f8f9fa;
}

.stChatMessage {
    border-radius:10px;
}
</style>
""", unsafe_allow_html=True)

# ---------- SESSION STATE ----------

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "👋 Привіт! Я TravelBot. Допоможу спланувати подорож."
        }
    ]

if "itinerary" not in st.session_state:
    st.session_state.itinerary = []

if "estimated_budget" not in st.session_state:
    st.session_state.estimated_budget = 0

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

# ---------- SIDEBAR ----------
with st.sidebar:

    st.title("⚙️ Налаштування")

    mode = st.selectbox(
        "Режим",
        ["Звичайний чат", "Travel Agent"]
    )

    temperature = st.slider("Temperature", 0.0, 1.0, 0.7)
    max_tokens = st.slider("Max Tokens", 100, 2000, 1000)

    if st.button("🗑 Очистити історію"):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.header("➕ Додати зупинку")

    with st.form("add_stop_form"):
        city = st.text_input("Місто")
        activity = st.text_input("Активність")
        days = st.number_input("Днів", min_value=1, value=1)

        submitted = st.form_submit_button("Додати")

        if submitted and city:
            st.session_state.itinerary.append({
                "city": city,
                "activity": activity,
                "days": days
            })
            st.success("Зупинку додано!")

    st.divider()

    daily_budget = st.number_input("€ на день", value=100)

    total_days = sum(stop["days"] for stop in st.session_state.itinerary)

    st.session_state.estimated_budget = total_days * daily_budget


# ---------- LAYOUT ----------
col_chat, col_info = st.columns([2, 1])

# ---------- CHAT ----------
with col_chat:

    st.subheader("💬 Планування подорожі")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    prompt = st.chat_input("Напишіть повідомлення...")

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Генерую..."):

                if mode == "Звичайний чат":

                    llm = ChatGoogleGenerativeAI(
                        model="gemini-2.5-flash",
                        temperature=temperature
                    )

                    response = llm.invoke([HumanMessage(content=prompt)])
                    answer = extract_answer(response)

                else:

                    result = agent.invoke({
                        "messages": [
                            HumanMessage(content=prompt)
                        ]
                    })

                    answer = extract_answer(result["messages"][-1])

                st.write(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


# ---------- INFO PANEL ----------
with col_info:

    st.subheader("🗺️ Маршрут")

    itinerary = st.session_state.itinerary

    if itinerary:

        df = pd.DataFrame(itinerary)
        st.dataframe(df, use_container_width=True)

        total_days = sum(item["days"] for item in itinerary)

        col1, col2 = st.columns(2)

        col1.metric("📅 Днів", total_days)
        col2.metric("💰 Бюджет", f"€{st.session_state.estimated_budget}")

        csv = df.to_csv(index=False)

        st.download_button(
            "📥 Експорт маршруту",
            csv,
            file_name="travel_plan.csv",
            mime="text/csv"
        )

    else:
        st.info("Маршрут порожній.")


# ---------- STATS ----------
st.divider()
st.subheader("📊 Статистика")

st.write(f"Кількість повідомлень: {len(st.session_state.messages)}")

approx_tokens = sum(
    len(extract_text(msg["content"]).split())
    for msg in st.session_state.messages
)

st.write(f"Приблизно токенів: {approx_tokens}")