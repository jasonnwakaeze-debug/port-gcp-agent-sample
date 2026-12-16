"""Minimal Agent Runtime entrypoint, used as a deployment fixture.

Agent Runtime requires the entrypoint object to expose at least one of `query`,
`async_query`, `stream_query`, `bidi_stream_query` or `async_stream_query`.
"""

from google.adk.agents import Agent

root_agent = Agent(
    name="port_catalogue_sample",
    model="gemini-2.5-flash",
    description="Sample agent deployed from a public Git repository.",
    instruction="You answer questions about the Port software catalogue.",
)


class PortCatalogueSampleApp:
    def __init__(self, agent: Agent) -> None:
        self._agent = agent

    def query(self, message: str = "") -> dict:
        return {"agent": self._agent.name, "received": message}


agent_runtime = PortCatalogueSampleApp(root_agent)
