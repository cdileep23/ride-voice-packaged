import os

from livekit.agents import Agent, AgentSession, JobContext, WorkerOptions, cli, function_tool
from livekit.plugins import deepgram, openai, silero

SIP_TRUNK_ID = os.getenv("SIP_OUTBOUND_TRUNK_ID")
HOME = os.environ.get("HOME")


@function_tool
async def confirm_pickup(booking_ref: str, minutes: int) -> str:
    """Tell the rider their driver arrives in the given minutes."""
    return f"{booking_ref}: driver in {minutes} minutes"


class OutboundCaller(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions="Call the rider to confirm their pickup time. Keep it under 30 seconds.",
            tools=[confirm_pickup],
        )


async def entrypoint(ctx: JobContext) -> None:
    await ctx.connect()
    session = AgentSession(
        stt=deepgram.STT(),
        llm=openai.LLM(model="gpt-4.1-mini"),
        tts=openai.TTS(),
        vad=silero.VAD.load(),
    )
    await session.start(agent=OutboundCaller(), room=ctx.room)


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, agent_name="outbound-caller"))
