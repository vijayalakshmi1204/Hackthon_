import google.generativeai as genai

genai.configure(api_key="YOUR_GEMINI_API_KEY")

model = genai.GenerativeModel("gemini-pro")

def analyze_symptoms(symptoms):

    prompt = f"""
    Patient symptoms: {symptoms}

    Give response in this format:

    Possible Condition:
    Urgency Level (Low / Medium / High):
    Advice:
    """

    response = model.generate_content(prompt)

    return response.text