Local Command-Line Chatbot (ATG Technical Assignment)

1. Project Overview

This project implements a Python-based command-line chatbot as per the ATG Technical Assignment. It utilizes a Hugging Face text generation model (gpt2) running locally.

The application is designed with a modular structure and maintains conversational context using a sliding window memory buffer. This buffer is combined with "few-shot" prompt engineering to guide the model toward factual, Q&A-style responses.

2. Project Structure

The codebase is organized into three distinct Python modules for maintainability and clarity:

model_loader.py: Handles the loading of the Hugging Face model (gpt2) and its corresponding tokenizer.

chat_memory.py: Contains the ChatMemory class, which manages the sliding window of conversation history and constructs the structured prompt.

interface.py: The main entry point and user-facing CLI. It integrates the model and memory, manages the input/output loop, and handles graceful termination.

3. Setup Instructions

Prerequisites

Python 3.7+

pip (Python package installer)

Installation

Ensure all project files (interface.py, model_loader.py, chat_memory.py, requirements.txt) are in the same directory.

Create a virtual environment (Recommended):

# Create the environment
python -m venv venv

# Activate the environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
# source venv/bin/activate


Install the required packages:

pip install -r requirements.txt


4. How to Run

After completing the setup, run the main interface script from your terminal:

python interface.py


Note: The first time you run the script, it will download the gpt2 model files (approximately 500MB). This is a one-time process. Once the model is loaded and you see the Chatbot is ready... message, you can begin the conversation.

To quit the chatbot, type /exit and press Enter.

5. Sample Interaction

The following output demonstrates the chatbot's expected behavior, including its ability to maintain context for follow-up questions.

Loading model and tokenizer for 'gpt2'...
This may take a moment on the first run as the model is downloaded.
Model and tokenizer loaded successfully.
Device set to use cpu

==================================================
Chatbot is ready. Type '/exit' to quit.
==================================================

User: What is the capital of France?
Bot: The capital of France is Paris.
User: And what about Italy?
Bot: The capital of Italy is Rome.
User: /exit
Exiting chatbot. Goodbye!
