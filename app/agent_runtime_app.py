"""Minimal ADK agent used as a deployment sample for the Port GCP catalogue."""

from google.adk.agents import Agent

root_agent = Agent(
    name="port_catalogue_sample",
    model="gemini-2.5-flash",
    description="Sample agent deployed from a public Git repository.",
    instruction="You answer questions about the Port software catalogue.",
)

agent_runtime = root_agent
