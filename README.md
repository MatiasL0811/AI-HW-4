# AI-HW-4
HW

from openai import OpenAI

client = OpenAI()

tests = [
    "Summarize the importance of sleep for college students in 3 bullet points.",
    "Summarize the importance of sleep for college students in one casual sentence."
]

for prompt in tests:
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )
    print("\nPROMPT:", prompt)
    print(response.output_text)
