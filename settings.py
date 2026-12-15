"""Settings read from environment variables (or a local .env file).

AI_MODE            "claude" uses Claude Haiku, "mock" uses the rule-based mocks (default "mock")
AI_MODEL           the Claude model ID (default "claude-haiku-5-5")
AI_TIMEOUT_SECONDS how long to wait for Claude before giving up (default 15)
AI_SIMULATE        demo/testing only: "error" or "bad_output" makes the ranker fail on purpose
"""
import os

from dotenv import load_dotenv

load_dotenv()


def ai_mode() -> str:
    return os.getenv("AI_MODE", "mock").strip().lower()


def ai_model() -> str:
    return os.getenv("AI_MODEL", "claude-haiku-5-5").strip()


def ai_timeout() -> float:
    try:
        return float(os.getenv("AI_TIMEOUT_SECONDS", "15"))
    except ValueError:
        return 15.0


def ai_simulate() -> str:
    return os.getenv("AI_SIMULATE", "").strip().lower()