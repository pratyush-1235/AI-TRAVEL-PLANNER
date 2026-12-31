# AI Travel Itinerary Planner

A Streamlit application that uses a Groq-hosted language model through LangChain to generate a personalized day-trip itinerary from a city and a user's interests.

## Features

- Accepts a destination city.
- Accepts comma-separated travel interests.
- Generates a concise, bulleted day-trip itinerary.
- Uses a language model through LangChain's ChatGroq integration.

## Tech stack

- Python
- Streamlit
- LangChain Core
- LangChain Groq
- Groq API

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/pratyush-1235/AI-TRAVEL-PLANNER.git
   cd AI-TRAVEL-PLANNER
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # macOS/Linux
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a local `.env` file:

   ```env
   GROQ_API_KEY=your_api_key
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

## Security

The API key is read from the environment. Keep `.env` local and never commit credentials to Git.
