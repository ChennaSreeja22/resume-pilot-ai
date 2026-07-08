import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def get_llm():
    """Return an LLM instance with Groq as primary and Gemini as fallback."""

    groq_key = os.getenv("GROQ_API_KEY")
    gemini_key = os.getenv("GEMINI_API_KEY")

    if groq_key:
        try:
            llm = ChatGroq(
                api_key=groq_key,
                model="llama-3.3-70b-versatile",
                temperature=0.2,
            )

            # Small test call to verify the key and availability
            llm.invoke("Reply with OK")

            print("Using Groq")
            return llm, "Groq", False

        except Exception as e:
            print(f"Groq unavailable: {e}")

    if gemini_key:
        print("Switching to Gemini")

        llm = ChatGoogleGenerativeAI(
            google_api_key=gemini_key,
            model="gemini-2.5-flash",
            temperature=0.2,
        )

        return llm, "Gemini", True

    raise Exception("No valid LLM API key found.")