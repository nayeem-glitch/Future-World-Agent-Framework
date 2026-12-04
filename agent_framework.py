"""Dependency-free in-process agent orchestration for Python 3.11+."""
import asyncio
from dataclasses import dataclass
from typing import Awaitable, Callable

@dataclass(frozen=True)
class Message:
    sender: str
    recipient: str
    payload: str

Handler = Callable[[Message], Awaitable[str]]

class AgentRegistry:
    def __init__(self):
        self._handlers: dict[str, Handler] = {}

    def register(self, name: str, handler: Handler) -> None:
        if not name or name in self._handlers:
            raise ValueError("Agent name must be nonempty and unique")
        self._handlers[name] = handler

    async def send(self, message: Message, *, timeout: float = 30) -> str:
        if message.recipient not in self._handlers:
            raise KeyError(message.recipient)
        return await asyncio.wait_for(
            self._handlers[message.recipient](message), timeout=timeout
        )

    async def pipeline(self, sender: str, agents: list[str], payload: str,
                       *, timeout: float = 30) -> str:
        """Pass each agent's output to the next; timeout applies per step."""
        for recipient in agents:
            payload = await self.send(Message(sender, recipient, payload),
                                      timeout=timeout)
            sender = recipient
        return payload
