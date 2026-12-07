import os

TOOLS_API_URL = os.getenv("TOOLS_API_URL", "http://localhost:8080")
AGENT_NAME = os.getenv("LIVEKIT_AGENT_NAME", "ride-voice")
SHELL = os.environ.get("SHELL", "/bin/sh")
TMPDIR = os.getenv("TMPDIR", "/tmp")
