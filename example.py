import asyncio
from agent_framework import AgentRegistry, Message

async def normalize(message: Message) -> str:
    return " ".join(message.payload.split())

async def summarize(message: Message) -> str:
    return f"Words: {len(message.payload.split())}"

async def main():
    registry = AgentRegistry()
    registry.register("normalize", normalize)
    registry.register("summarize", summarize)
    print(await registry.pipeline("user", ["normalize", "summarize"], "hello   world"))

if __name__ == "__main__":
    asyncio.run(main())
