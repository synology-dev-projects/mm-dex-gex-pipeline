import os
from common_lib.connectors.tradingedge.dexgex import get_mm_dex_gex_data

from google import genai
from google.genai import types

# 1. Initialize the client (it automatically picks up GEMINI_API_KEY)
client = genai.Client()

# 2. Configure the model and attach your tools
config = types.GenerateContentConfig(
    temperature=0.2,
    tools=[get_mm_dex_gex_data] 
)

# 3. Start a stateful chat session
chat = client.chats.create(
    model="gemini-3.5-flash",
    config=config
)

# 4. Send your prompt
response = chat.send_message("Can you check the dex and gex data api for me a see how many tickers you can query until we hit the limit?")
print(response.text) 