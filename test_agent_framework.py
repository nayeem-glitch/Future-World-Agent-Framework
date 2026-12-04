import unittest
import asyncio
from agent_framework import AgentRegistry, Message

class RegistryTests(unittest.IsolatedAsyncioTestCase):
    async def test_pipeline(self):
        registry = AgentRegistry()
        async def upper(message):
            return message.payload.upper()
        async def suffix(message):
            return message.payload + "!"
        registry.register("upper", upper)
        registry.register("suffix", suffix)
        self.assertEqual(await registry.pipeline("user", ["upper", "suffix"], "hello"), "HELLO!")

    async def test_missing_agent(self):
        with self.assertRaises(KeyError):
            await AgentRegistry().send(Message("user", "missing", "hello"))

    async def test_duplicate(self):
        registry = AgentRegistry()
        async def handler(message):
            return message.payload
        registry.register("a", handler)
        with self.assertRaises(ValueError):
            registry.register("a", handler)

    async def test_timeout(self):
        registry = AgentRegistry()
        async def slow(message):
            await asyncio.sleep(1)
            return message.payload
        registry.register("slow", slow)
        with self.assertRaises(TimeoutError):
            await registry.send(Message("user", "slow", "hello"), timeout=0.01)
