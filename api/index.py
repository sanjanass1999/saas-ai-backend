from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

@app.get("/", response_class=PlainTextResponse)
def idea():

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": "Come up with a new business idea for AI Agents"
            }
        ]
    )

    return response.choices[0].message.content