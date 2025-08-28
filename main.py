from openai import OpenAI
import chainlit as cl

client = OpenAI(
    api_key="AIzaSyBuDT4SVnQKbAlpzU-ihsXt_mlTSPFc8JA",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

@cl.on_message
async def simple_function(input: cl.Message):
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[
            {"role":"system", "content": "You are a helpfull ai assitant."},
            {"role": "user", "content": input.content}
        ]
    )

    output = response.choices[0].message.content
    await cl.Message(output).send()

# uv run main.py
# uv run chainlit run main.py