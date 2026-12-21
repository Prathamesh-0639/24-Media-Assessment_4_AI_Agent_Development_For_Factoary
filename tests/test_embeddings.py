import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("NVIDIA_API_KEY"),
    base_url="https://integrate.api.nvidia.com/v1",
    timeout=90,
    max_retries=0
)

print("Connecting to NVIDIA Text Embedding API...")

try:
    response = client.embeddings.create(
        model="nvidia/nemotron-3.5-embed-8b",
        input=[
            "High machine temperature may indicate cooling system failure.",
            "Excessive vibration may indicate bearing wear or shaft misalignment.",
            "Low lubrication can cause mechanical friction and overheating."
        ],
        encoding_format="float",
        extra_body={
            "input_type": "passage",
            "modality": "text",
            "truncate": "END"
        }
    )

    print("\nSUCCESS! NVIDIA TEXT EMBEDDINGS GENERATED")

    for index, item in enumerate(response.data):
        print(f"\nDocument {index + 1}")
        print("Dimensions:", len(item.embedding))
        print("First 5 values:", item.embedding[:5])

except Exception as error:
    print("\nAPI ERROR:", repr(error))

    if hasattr(error, "response") and error.response is not None:
        print(error.response.text)