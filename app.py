import os
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel
from agents.run import RunConfig
import chainlit as cl

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set in .env file!")

external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

lyric_analyst = Agent(
    name="LyricAnalyst",
    instructions="""
    You are a lyric poetry analyst. Analyze the poem and explain whether it expresses deep personal emotions and feelings such as love, sadness, or joy.
    If not, say clearly that it is not lyric poetry.
    """,
    model=model
)

narrative_analyst = Agent(
    name="NarrativeAnalyst",
    instructions="""
    You are a narrative poetry analyst. Determine whether the poem tells a story with characters, events, and progression.
    If not, say clearly that it is not narrative poetry.
    """,
    model=model
)

dramatic_analyst = Agent(
    name="DramaticAnalyst",
    instructions="""
    You are a dramatic poetry analyst. Check if the poem seems like it is meant to be performed on stage by a character.
    If not, say clearly that it is not dramatic poetry.
    """,
    model=model
)
triage_agent = Agent(
    name="TriageAgent",
    instructions="""
   Analyze the given poem and determine whether it belongs to the lyric, narrative, or dramatic genre.

    - If the poem expresses personal feelings (e.g. sadness, love, joy), hand it off to the 'LyricAnalyst'.
    - If it tells a story (e.g. with characters, events, setting), hand it off to the 'NarrativeAnalyst'.
    - If it is written like a performance or monologue, hand it off to the 'DramaticAnalyst'.
    
    Use tools to delegate the classification task.
    """,
    model=model,
    handoffs=[lyric_analyst, narrative_analyst, dramatic_analyst]
)

poet_agent = Agent(
    name="PoetAgent",
    instructions="You are a poet. Pass the poem to the triage agent for classification.",
    model=model
)

@cl.on_message
async def handle_message(message: cl.Message):
    poem = message.content
    response = await Runner.run(triage_agent, input=poem, run_config=config)

    await cl.Message(content=f"✍ Analysis:\n{response.final_output}").send()