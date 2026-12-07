from livekit.agents import Agent, AgentSession, JobContext, WorkerOptions, cli
from livekit.plugins import anthropic, deepgram, silero

from ride_voice.config import AGENT_NAME
from ride_voice.tools import book_ride, cancel_booking, get_ride_options

INSTRUCTIONS = (
    "You book rides by phone. Never invent a fare or an ETA; quote only what the tools return. "
    "Read back car type, fare, pickup, destination and payment before booking."
)


class RideAgent(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions=INSTRUCTIONS,
            tools=[get_ride_options, book_ride, cancel_booking],
        )


async def entrypoint(ctx: JobContext) -> None:
    await ctx.connect()
    session = AgentSession(
        stt=deepgram.STT(model="nova-3"),
        llm=anthropic.LLM(model="claude-sonnet-4-5"),
        tts=deepgram.TTS(model="aura-asteria-en"),
        vad=silero.VAD.load(),
    )
    await session.start(agent=RideAgent(), room=ctx.room)


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, agent_name=AGENT_NAME))
