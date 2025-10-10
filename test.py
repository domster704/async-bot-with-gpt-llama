from huggingface_hub import InferenceClient

client = InferenceClient("http://127.0.0.1:8050")
"""
I was born beneath the light of two moons — the silver and the crimson. From the moment I took my first breath, the elements whispered my name. The winds carried my thoughts, the fire obeyed my emotions, and the earth trembled beneath my fears. My mother said it was a blessing. My teacher said it was a curse. But deep within, I knew — it was a calling. Now, as the moons align once more, the ancient temple opens its doors for the first time in a thousand years.
"""


"""
I step through the temple gates, feeling the pulse of magic in the air.
"""


def main():
    print("🧙‍♂️ Write the backstory of your legend:")
    story_intro = input("> ")

    system_prompt = f"""
You are the god of the universe, telling an ancient fantasy legend.
Write poetically, with vivid magical imagery, as if you were narrating a myth.
Do not mention the real world.
Avoid lists or summaries — write like a true storyteller.
Use first-person perspective and include many dialogues.
Create an atmosphere of magic, mystery, and adventure.
Always end your response with the question: "What do you want to do next?"

Backstory: {story_intro}
"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "assistant", "content": "The story begins."},
    ]

    while True:
        user_choice = input("👤 What do you want to do next? (type 'exit' to quit)\n> ")
        if user_choice.lower() == "exit":
            break

        messages.append({"role": "user", "content": user_choice})

        response = client.chat_completion(
            model="tgi",
            messages=messages,
            temperature=0.8,
            top_p=0.9,
            max_tokens=220,
        )

        bot_reply = response.choices[0].message["content"].strip()
        print(f"\n🤖 {bot_reply}\n")

        messages.append({"role": "assistant", "content": bot_reply})


if __name__ == "__main__":
    main()
