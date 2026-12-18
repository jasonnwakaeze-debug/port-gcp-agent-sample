"""Agent Runtime entrypoint for the Port catalogue sample agent.

The entrypoint object is wrapped in `AdkApp`, which is what Agent Runtime introspects to register
the methods an engine publishes. A hand-written wrapper exposing `query` registers nothing, so the
engine comes back with no class methods and cannot be invoked at all.
"""

from google.adk.agents import Agent
from vertexai.agent_engines import AdkApp

root_agent = Agent(
    name="port_catalogue_sample",
    model="gemini-2.5-flash",
    description="Sample agent deployed from a public Git repository.",
    instruction="You answer questions about the Port software catalogue.",
)

agent_runtime = AdkApp(agent=root_agent)
