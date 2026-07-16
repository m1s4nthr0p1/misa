import litellm
litellm.ssl_verify = False
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

from .system_prompt import system_prompt
from .tools import split_time, get_weather, get_current_date


root_agent = Agent(
    name="studybuddy_agent",
    model=LiteLlm(
        model="openrouter/nvidia/nemotron-3-ultra-550b-a55b:free"
    ),
    instruction=system_prompt,
    tools=[split_time, get_weather, get_current_date],
)
