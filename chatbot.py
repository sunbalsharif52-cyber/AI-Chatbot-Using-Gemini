from google import genai

with open("secret_key.txt", "r") as file:
    api_key = file.read().strip()

client = genai.Client(api_key=api_key)

print("AI Bot ready! Type 'exit' to stop.")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("Bot: Goodbye!")
        break

    print("Bot is thinking...")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user
    )

    print("Bot:", response.text)