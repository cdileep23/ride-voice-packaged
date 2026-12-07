import os

from anthropic import Anthropic

client = Anthropic(api_key=os.environ["ANALYTICS_ANTHROPIC_KEY"])


def summarize(trips: list[dict]) -> str:
    reply = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=200,
        messages=[
            {
                "role": "user",
                "content": f"Summarize these trips for a rider in two sentences: {trips}",
            }
        ],
    )
    return reply.content[0].text
