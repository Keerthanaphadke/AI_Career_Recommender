import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_career_recommendation(skills: str, interests: str):
    prompt = f"""
    Based on these details dont make it lengthy give for about 50 words for each path:
    Skills: {skills}
    Interests: {interests}

    Suggest 3 suitable career paths.
    For each path, explain:
    - Why it fits the person
    - Future scope
    - One roadmap to start
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
