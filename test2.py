from huggingface_hub import InferenceClient

client = InferenceClient("http://127.0.0.1:9080")


# I am a magician born under the sign of two moons. Since I was a child, I have heard the whispers of the elements, and one day they called my name. I didn't know then that I would have to pay more for this gift than for my life.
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
        {"role": "assistant", "content": "The story begins."}
    ]

    while True:
        user_choice = input("👤 What do you want to do next? (type 'exit' to quit)\n> ")
        if user_choice.lower() == "exit":
            break

        messages.append({"role": "user", "content": user_choice})

        response = client.chat_completion(
            model="tgi",
            messages=messages,
            temperature=0.7,
            top_p=0.9,
            max_tokens=220,
            seed=42,
        )

        bot_reply = response.choices[0].message["content"].strip()
        print(f"\n🤖 {bot_reply}\n")

        messages.append({"role": "assistant", "content": bot_reply})


if __name__ == "__main__":
    main()
