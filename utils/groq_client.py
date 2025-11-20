import os
from groq import Groq
from typing import Dict, Any

def generate_remarks(fat: float, snf: float, grade: str) -> str:
    """Generate AI-powered remarks using Groq LLM."""
    try:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise Exception("GROQ_API_KEY not found")
            
        client = Groq(api_key=api_key)
        
        prompt = f"""You are a dairy expert. Analyze this milk sample and provide 2-3 very brief remarks (max 15 words each):

Fat: {fat}%, SNF: {snf}%, Grade: {grade}

Provide concise, actionable feedback for the farmer. Be direct and practical."""

        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.1-8b-instant",
            temperature=0.3,
            max_tokens=150
        )
        
        return response.choices[0].message.content.strip()
    
    except Exception as e:
        print(f"Groq API Error: {e}")  # Debug info
        # Fallback to rule-based remarks if API fails
        remarks = []
        if fat < 3.5:
            remarks.append("Fat is below ideal range.")
        else:
            remarks.append("Fat is within acceptable range.")
        
        if snf < 8.5:
            remarks.append("SNF is slightly low.")
        else:
            remarks.append("SNF is within acceptable range.")
            
        return " ".join(remarks)