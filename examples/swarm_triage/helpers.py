from anthropic import Anthropic

client = Anthropic()


def label_ticket(text: str) -> str:
    reply = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=32,
        messages=[{"role": "user", "content": f"Label this support ticket in one word: {text}"}],
    )
    return reply.content[0].text
