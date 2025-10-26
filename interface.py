import sys
from transformers import pipeline
from model_loader import load_model_and_tokenizer
from chat_memory import ChatMemory


def run_chat():
    model_name = "gpt2"

    # Load model and tokenizer
    model, tokenizer = load_model_and_tokenizer(model_name)

    try:
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token

        generator = pipeline(
            "text-generation",
            model=model,
            tokenizer=tokenizer,
            pad_token_id=tokenizer.eos_token_id
        )
    except Exception as e:
        print(f"Error creating text-generation pipeline: {e}", file=sys.stderr)
        sys.exit(1)

    # Initialize chat memory
    memory = ChatMemory(tokenizer, window_size=3)

    print("\n" + "=" * 50)
    print("Chatbot is ready. Type '/exit' to quit.")
    print("=" * 50 + "\n")

    while True:
        try:
            user_message = input("User: ")
        except EOFError:
            print("\nExiting chatbot. Goodbye!")
            break

        user_message = user_message.strip()

        # Exit condition
        if user_message.lower() == "/exit":
            print("Exiting chatbot. Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Create prompt with memory
            prompt = memory.get_prompt(user_message)

            # Generate model response
            outputs = generator(
                prompt,
                max_new_tokens=60,
                num_return_sequences=1
            )

            full_text = outputs[0]['generated_text']
            bot_message = full_text[len(prompt):].strip()

            # Clean the response
            if "\n" in bot_message:
                bot_message = bot_message.split("\n")[0]

            bot_message = bot_message.replace(tokenizer.eos_token, "")

            if not bot_message:
                bot_message = "I'm not sure how to respond to that."

            print(f"Bot: {bot_message}")

            # Store conversation in memory
            memory.add_message(user_message, bot_message)

        except Exception as e:
            print(f"\nAn error occurred during generation: {e}", file=sys.stderr)
            print("Restarting the loop. Please try again.")


if __name__ == "__main__":
    run_chat()
