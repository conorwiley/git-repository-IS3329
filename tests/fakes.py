"""Fake Claude clients for tests. They copy the shape of anthropic.Anthropic().messages.parse
so ClaudeNeedsExtractor and ClaudeRanker can be tested without a key or the internet."""
from types import SimpleNamespace

import anthropic
import httpx2

REQUEST = httpx2.Request("POST", "https://api.anthropic.com/v1/messages")


class FakeClient:
    def __init__(self, parsed_output=None, error=None, stop_reason="end_turn"):
        self.calls = []
        self.messages = SimpleNamespace(parse=self.parse)
        self.parsed_output = parsed_output
        self.error = error
        self.stop_reason = stop_reason

    def parse(self, **kwargs):
        self.calls.append(kwargs)
        if self.error:
            raise self.error
        return SimpleNamespace(stop_reason=self.stop_reason, parsed_output=self.parsed_output)


def timeout_error():
    return anthropic.APITimeoutError(request=REQUEST)


def connection_error():
    return anthropic.APIConnectionError(request=REQUEST)


def server_error():
    response = httpx2.Response(529, request=REQUEST)
    return anthropic.APIStatusError("Overloaded", response=response, body=None)