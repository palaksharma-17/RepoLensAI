
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is missing. Please add it to your .env file."
    )

client = Groq(api_key=GROQ_API_KEY)




def test_groq():

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": "Explain what a Python function is in simple words."
            }
        ]
    )

    return response.choices[0].message.content
def explain_code(source_code: str):

    prompt = f"""
    You are an expert Python code explainer.

    Explain the following Python code in simple language.

    Cover:
    1. What the code does.
    2. How it works.
    3. Important functions and variables.
    4. Inputs and outputs.

    Code:
    {source_code}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content