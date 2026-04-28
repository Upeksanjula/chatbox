import os
import google.generativeai as genai
from PyPDF2 import PdfReader

def get_model():
    """Initializes the Generative AI model[cite: 23]."""
    api_key = os.getenv("GEMINI_API_KEY")
    genai.configure(api_key=api_key)
    return genai.GenerativeModel('gemini-2.5-flash')

def extract_text_from_pdf(pdf_file):
    """Preprocesses the PDF to extract raw text[cite: 15, 21]."""
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def generate_policy_summary(text, model):
    """
    Generates a summary focusing on goals, strategies, and direction[cite: 47, 48, 49, 50].
    """
    prompt = f"""
    Analyze the following policy document and provide a concise summary.
    The summary MUST clearly highlight:
    1. The main goals of the policy.
    2. Key measures or strategies mentioned.
    3. The overall direction of the policy.
    
    Policy Text: {text[:15000]}
    """
    response = model.generate_content(prompt)
    return response.text

def generate_adaptation(summary, scenario, model):
    """
    Adapts the summary for a specific context/scenario[cite: 16, 55, 57].
    """
    prompt = f"""
    Original Policy Summary: {summary}
    
    Context/Scenario: {scenario}
    
    Task: Rewrite and adapt the policy draft for the scenario above.
    Requirements:
    - Reflect the specific constraints of the scenario[cite: 53].
    - Maintain a professional policy-style tone[cite: 59].
    - Ensure it is clearly differentiated from a general summary[cite: 58].
    """
    response = model.generate_content(prompt)
    return response.text