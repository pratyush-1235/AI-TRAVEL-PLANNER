import os
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

# Load credentials from the environment or a local, untracked .env file.
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("GROQ_API_KEY is missing. Set it in your environment or local .env file.")
    st.stop()

llm = ChatGroq(
    temperature=0,
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile",
)

itinerary_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful travel assistant. Create a day-trip itinerary "
            "for {city} based on the user's interests: {interests}. "
            "Provide a brief, bulleted itinerary.",
        ),
        ("human", "Create an itinerary for my day trip."),
    ]
)


def create_itinerary(city: str, interests: str) -> str:
    """Generate a personalized day-trip itinerary."""
    response = llm.invoke(
        itinerary_prompt.format_messages(city=city, interests=interests)
    )
    return response.content


st.title("🌍 AI Travel Itinerary Planner")
st.write("Enter a city and your interests to generate a personalized day-trip itinerary.")

city = st.text_input("Enter the city for your day trip")
interests = st.text_area("Enter your interests (comma-separated)")

if st.button("Generate Itinerary"):
    if city.strip() and interests.strip():
        with st.spinner("Creating your itinerary..."):
            try:
                itinerary = create_itinerary(city, interests)
                st.subheader("Generated Itinerary")
                st.write(itinerary)
            except Exception as exc:
                st.error(f"Unable to generate the itinerary: {exc}")
    else:
        st.warning("Please enter both a city and your interests.")
