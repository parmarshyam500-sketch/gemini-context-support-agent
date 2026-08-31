import os
import google.generativeai as genai

# Configure the Gemini API client
API_KEY = os.getenv("GEMINI_API_KEY", "YOUR_API_KEY_HERE")
genai.configure(api_key=API_KEY)

def generate_contextual_response(prompt: str) -> str:
    """Generate aligned output with structured prompt constraints."""
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(prompt)
        return response.text
    except Exception as exc:
        return f"Service unreachable: {str(exc)}"

if __name__ == "__main__":
    sample_query = "Summarize the role of prompt engineering in LLM evaluation."
    print("Agent Query Result:\n", generate_contextual_response(sample_query))
