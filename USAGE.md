# Future World Agent Framework

An early-stage, dependency-free Python prototype for in-process asynchronous agent communication and sequential task orchestration.

## Quick start

Requires Python 3.11 or newer. Clone this repository, then run:

    python example.py
    python -m unittest -v

The example normalizes text and counts its words using two cooperating handlers. Register your own async handlers with AgentRegistry.register, send a Message with AgentRegistry.send, or compose handlers using AgentRegistry.pipeline.

This prototype does not include an LLM provider, distributed messaging, persistence, authentication, or production security guarantees. It is a standalone implementation, not a release of the private Future World application.

## Contributions

Bug reports, tests, and small improvements are welcome. Do not commit credentials or private data.
