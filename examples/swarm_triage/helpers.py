from openai import OpenAI

client = OpenAI()


def label_ticket(text: str) -> str:
    reply = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": f"Label this support ticket in one word: {text}"}],
    )
    return reply.choices[0].message.content
