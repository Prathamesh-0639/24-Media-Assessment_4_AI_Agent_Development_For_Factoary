import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("NVIDIA_API_KEY")

if not api_key:
    raise ValueError(
        "NVIDIA_API_KEY not found in .env file"
    )

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=api_key,
    timeout=60.0,
    max_retries=2
)

def ask_nemotron(prompt: str) -> str:
    """
    Send a prompt to NVIDIA Nemotron
    and return the generated response.
    """

    response = client.chat.completions.create(
        model="nvidia/nemotron-3.5-super-vl-120b-a12b",

        messages=[
            {
                "role": "system",
                "content": (
                    "You are an industrial predictive maintenance "
                    "AI assistant. Provide concise, structured "
                    "and safe recommendations. Use only supplied "
                    "information. Never claim to control real "
                    "industrial equipment."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.3,
        max_tokens=1500,
        stream=False
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("Nemotron returned an empty response")

    return content