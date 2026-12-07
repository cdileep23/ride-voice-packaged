import httpx
from livekit.agents import function_tool

from ride_voice.config import TOOLS_API_URL


@function_tool
async def get_ride_options(pickup_place_id: str, dropoff_place_id: str) -> dict:
    """Ride tiers with fare ranges and pickup times."""
    async with httpx.AsyncClient() as client:
        reply = await client.post(
            f"{TOOLS_API_URL}/get_ride_options",
            json={"pickup_place_id": pickup_place_id, "dropoff_place_id": dropoff_place_id},
        )
        return reply.json()


@function_tool
async def book_ride(confirmation_token: str) -> dict:
    """Book the ride the caller confirmed."""
    async with httpx.AsyncClient() as client:
        reply = await client.post(
            f"{TOOLS_API_URL}/book_ride", json={"confirmation_token": confirmation_token}
        )
        return reply.json()


@function_tool
async def cancel_booking(booking_ref: str) -> dict:
    """Cancel a booking after the caller accepts the fee."""
    async with httpx.AsyncClient() as client:
        reply = await client.post(f"{TOOLS_API_URL}/cancel", json={"booking_ref": booking_ref})
        return reply.json()
