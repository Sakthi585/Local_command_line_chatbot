from collections import deque

class ChatMemory:
    
    def __init__(self, tokenizer, window_size=3):
       
        self.buffer = deque(maxlen=window_size)
        self.tokenizer = tokenizer

    def add_message(self, user_message, bot_message):
       
        self.buffer.append({"user": user_message, "bot": bot_message})

    def get_prompt(self, new_message):
        
       
        prompt = "This is a conversation with a helpful AI assistant that provides factual answers in a Q&A format.\n\n"
        
        
        prompt += "User: What is the capital of France?\nBot: The capital of France is Paris.\n\n"
        prompt += "User: And what about Italy?\nBot: The capital of Italy is Rome.\n\n"

        
        for turn in self.buffer:
            user_turn = turn['user']
            bot_turn = turn['bot']
            prompt += f"User: {user_turn}\nBot: {bot_turn}\n\n"
        
        
        prompt += f"User: {new_message}\nBot:"
        
        return prompt

    def clear(self):
       
        self.buffer.clear()

