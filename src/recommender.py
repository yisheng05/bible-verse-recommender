import os
import json
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from typing import List

load_dotenv()

# Initialize the Gemini Client
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

class VerseRecommendation(BaseModel):
    reference: str
    text_nivuk: str
    text_nkjv: str
    explanation: str

class RecommenderResponse(BaseModel):
    analysis: str
    verses: List[VerseRecommendation]

def get_bible_recommendations(user_input: str) -> RecommenderResponse:
    """
    Calls Google Gemini to analyze user input and provide biblical parallels and verses.
    """
    prompt = f"""
You are an empathetic, theologically sound Bible Verse Recommender.
Please read the user's situation and feelings below:

USER INPUT:
{user_input}

TASKS:
1. Sieve out the user's core feelings, beliefs, and potential past trauma or current situational context based on the input.
2. Analyze the Bible to find narrative parallels between what the user is going through and what specific biblical characters experienced (e.g., David's anxiety, Moses' self-doubt, Paul's thorn in the flesh, Joseph's betrayal).
3. Apply basic theological, orthodox Christian concepts to share key informational truths that address the core issues.
4. Select exactly 5 to 7 relevant biblical passages to accompany these truths. 
   - For each passage, provide the exact text in BOTH NIVUK (New International Version UK) and NKJV (New King James Version).
   - Explain briefly why each passage helps the user.

FORMATTING REQUIREMENTS:
You must return the response EXACTLY as a JSON object matching this schema. Focus on a compassionate, encouraging tone in the analysis.

JSON SCHEMA:
{{
  "analysis": "A compassionate, 2-3 paragraph markdown-formatted text addressing their feelings, explaining the biblical character parallel, and sharing core theological truths.",
  "verses": [
    {{
      "reference": "Book Chapter:Verse (e.g., Psalm 23:1-2)",
      "text_nivuk": "The verse text according to the NIVUK translation.",
      "text_nkjv": "The verse text according to the NKJV translation.",
      "explanation": "A short, 1-2 sentence explanation connecting the verse to their specific situation."
    }}, ... (exactly 5 to 7 verses)
  ]
}}
"""

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
        config={
            'response_mime_type': 'application/json',
            'response_schema': RecommenderResponse,
            'temperature': 0.7
        }
    )
    
    # Parse the response dictionary to a Pydantic object
    result_dict = json.loads(response.text)
    return RecommenderResponse(**result_dict)

