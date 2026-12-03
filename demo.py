"""Hands-on lab demo: call Claude on Vertex AI, then call it again with a tool.

Fill in your own GCP_PROJECT, LOCATION and MODEL in a .env file (copy
.env.example first). Run with your own credentials. Never commit a real key.

Steps in this file mirror the README lab:
  1. A plain Claude call.
  2. The same kind of question with a tool available -- Claude decides to
     call it, we run it, send the result back, and print the final answer
     plus the full transcript.
"""

import json
import os

from anthropic import AnthropicVertex
from dotenv import load_dotenv

load_dotenv()

client = AnthropicVertex(
    project_id=os.environ["GCP_PROJECT"],
    region=os.environ.get("VERTEX_LOCATION", "us-east5"),
)

MODEL = os.environ.get("CLAUDE_MODEL", "<your-claude-model-id>")


def get_weather(city: str) -> str:
    """Stand-in lookup for the lab: a fixed answer, so the teaching point
    (the tool-use round trip) is visible without a live weather API."""
    canned = {
        "boston": "Sunny, 4C, light wind.",
        "san francisco": "Foggy morning, 14C, clearing by noon.",
        "fresno": "Clear, 18C, light wind.",
    }
    return canned.get(city.lower(), f"No canned forecast for {city}.")


TOOLS = [
    {
        "name": "get_weather",
        "description": "Look up the current weather for a city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city to look up, e.g. Boston.",
                },
            },
            "required": ["city"],
        },
    },
]

# Step 1: a plain call
message = client.messages.create(
    model=MODEL,
    max_tokens=512,
    messages=[{"role": "user", "content": "In one sentence, what is Vertex AI?"}],
)
print(message.content[0].text)
print("Usage:", message.usage)

# Step 2: ask a question only the tool can answer
messages = [
    {
        "role": "user",
        "content": "What is the weather like in Boston right now?",
    }
]
response = client.messages.create(
    model=MODEL,
    max_tokens=512,
    tools=TOOLS,
    messages=messages,
)

# Step 3: if Claude called the tool, run it and send the result back
tool_use = next(
    (block for block in response.content if block.type == "tool_use"), None
)
if tool_use is None:
    print("\nClaude did not call a tool. Try rephrasing so the question "
          "needs the lookup.")
else:
    print(f"\nClaude called {tool_use.name} with {tool_use.input}")
    result = get_weather(tool_use.input["city"])
    print("Tool result:", result)

    messages.append({"role": "assistant", "content": response.content})
    messages.append(
        {
            "role": "user",
            "content": [
                {
                    "type": "tool_result",
                    "tool_use_id": tool_use.id,
                    "content": result,
                }
            ],
        }
    )
    final = client.messages.create(
        model=MODEL,
        max_tokens=512,
        tools=TOOLS,
        messages=messages,
    )
    print("\nFinal answer:", final.content[0].text)

    # Step 4: read the transcript
    print("\n--- Transcript ---")
    for msg in messages:
        print(json.dumps(msg, default=str)[:400])
    print("Final:", json.dumps(final.content, default=str)[:400])
