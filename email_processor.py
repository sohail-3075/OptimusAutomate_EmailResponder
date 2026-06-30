from groq import Groq
from config import GROQ_API_KEY

# Groq Client Initialize karna
client = Groq(api_key=GROQ_API_KEY)

# 🚀 PRODUCTION READY MODEL DEFINITION
MODEL_NAME = "llama-3.1-8b-instant"

def categorize_email(email_content: str) -> str:
    """Email ka intent identify karta hai: Inquiry, Complaint, ya Support."""
    prompt = f"""
    You are an expert customer operations manager. Analyze the following email and categorize it into EXACTLY ONE of these categories: [Inquiry, Complaint, Support].
    Do not add any extra text, pleasantries, or explanations. Just return the single word.

    Email Content:
    "{email_content}"
    """
    
    response = client.chat.completions.create(
        model=MODEL_NAME,  # 🚀 Fixed: Purana model naye model se replace kar diya
        messages=[{"role": "user", "content": prompt}],
        temperature=0.0  # Temperature 0 takay output strict aur accurate ho
    )
    return response.choices[0].message.content.strip()

def generate_reply(email_content: str, category: str) -> str:
    """Category ke mutabiq human-like professional response generate karta hai."""
    
    # Category wise dynamic tone setting
    if category == "Complaint":
        tone_instruction = "Be extremely empathetic, apologize for the inconvenience, and assure quick resolution."
    elif category == "Support":
        tone_instruction = "Be helpful, structured, and guide the user with clear next steps."
    else:  # Inquiry
        tone_instruction = "Be enthusiastic, informative, and professional."

    prompt = f"""
    You are a professional customer support executive. Draft a reply to the incoming email below.
    
    Instructions:
    - Tone: {tone_instruction}
    - Keep it concise, natural, and human-like.
    - Use placeholders like [Your Name] for signature.
    - Do not sound like a generic AI robot.

    Incoming Email:
    "{email_content}"
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,  # 🚀 Now it will correctly read the global variable
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7  # 0.7 creativity ke liye taake response natural lage
    )
    return response.choices[0].message.content