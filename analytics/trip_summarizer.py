import os

from google import genai

client = genai.Client(
    vertexai=True,
    project=os.getenv("GOOGLE_CLOUD_PROJECT"),
    location=os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1"),
)


def summarize(trips: list[dict]) -> str:
    reply = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Summarize these trips for a rider in two sentences: {trips}",
    )
    return reply.text
