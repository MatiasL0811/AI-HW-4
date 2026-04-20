from openai import OpenAI

client = OpenAI()

prompts = [
    "Explain recursion in one sentence.",
    "Explain recursion like I'm 5 years old."
]

for prompt in prompts:
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    print("\nPROMPT:", prompt)
    print("RESPONSE:", response.output_text)