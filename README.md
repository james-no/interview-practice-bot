# Interview Practice Bot

A command-line chatbot for practicing interviews, built in Python with the Azure OpenAI API (GPT-4.1).

## What it does

1. Asks what role you're interviewing for.
2. Asks three role-specific interview questions, one at a time.
3. Rates each answer from 1 to 5 and gives feedback on it.
4. Gives an overall summary of the session at the end.

The full conversation history is sent with each request, so the bot remembers your earlier answers when it writes feedback and the final summary.

## How I built it

I built this in December 2025 by following a guided project my mentor recommended. It taught me how multi-turn conversations work with an AI API: keeping a running message history, giving the model a system prompt, and asking it to evaluate answers in a set format. I use it for my own interview practice.

## Run it

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file with your Azure OpenAI key:

```
AZURE_API_KEY=your_api_key_here
```

The code points to my Azure OpenAI resource. To use your own, change `endpoint` and `deployment` at the top of `interview_bot.py`. Then run:

```bash
python3 interview_bot.py
```

The `.env` file is listed in `.gitignore`, so the key stays out of the repository.

## Built with

Python · Azure OpenAI (GPT-4.1) · python-dotenv

## Author

James No · [GitHub](https://github.com/james-no) · [Portfolio](https://james-no.github.io)
