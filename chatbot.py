from gpt4all import GPT4All

model = GPT4All("orca-mini-3b-gguf2-q4_0.gguf", device="cpu", n_threads=8)

print("Fast Offline Chatbot (type quit to exit)")

with model.chat_session():
    while True:
        user = input("You: ")
        if user.lower() == "quit":
            break

        print("Bot: ", end="", flush=True)
        for token in model.generate(user, max_tokens=40, streaming=True):
            print(token, end="", flush=True)
        print()