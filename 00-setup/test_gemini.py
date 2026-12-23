from google import genai

client = genai.Client() # reads GEMINI_API_KEY automatically
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="In one sentence, what will I learn at a Gemini codelab?"
)
print(interaction.output_text)
