# Project 2: Interview Practice Bot

AI-powered interview practice tool that asks questions, evaluates answers, and provides feedback.

## What You'll Learn

- **Multi-turn conversations**: Maintaining context across multiple exchanges
- **Conversation history management**: Keeping track of what's been said
- **Response evaluation**: Having AI assess and provide feedback
- **State management**: Tracking interview progress

## Project Structure

```
interview-practice-bot/
├── .env                    # Your API key (don't commit!)
├── requirements.txt        # Python dependencies
├── interview_bot.py        # Main interview bot
└── README.md              # This file
```

## Setup Instructions

### Step 1: Create Virtual Environment

```bash
cd ~/foundry-projects/interview-practice-bot
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install openai python-dotenv
```

Or use requirements.txt:
```bash
pip install -r requirements.txt
```

### Step 3: Configure API Key

Create a `.env` file:
```
AZURE_API_KEY=your_api_key_here
```

### Step 4: Build the Bot

Create `interview_bot.py` following the implementation guide below.

## Implementation Guide

### Phase 1: Basic Structure (15 min)

**Goal**: Get the basic conversation loop working

**What to build**:
1. Import necessary libraries
2. Load API key from .env
3. Set up Azure OpenAI client
4. Create a conversation history list
5. Create a simple input/output loop

**Key concepts**:
- `messages` list stores the entire conversation
- Each message has a `role` (system/user/assistant) and `content`
- You keep adding to this list for context

**Testing**: Bot should be able to have a basic back-and-forth conversation

### Phase 2: Interview Roles (10 min)

**Goal**: Ask user what role they're interviewing for

**What to build**:
1. Add a system prompt that sets the bot as an interviewer
2. Ask user to specify their target job role
3. Store the role for later use

**System prompt example**:
```
You are an experienced technical interviewer. You will conduct a professional 
interview based on the job role the candidate specifies.
```

**Testing**: Bot should ask for your role and acknowledge it

### Phase 3: Question Generation (15 min)

**Goal**: Generate relevant interview questions based on role

**What to build**:
1. After getting the role, generate 3-5 interview questions
2. Ask questions one at a time
3. Wait for user's answer before moving to next question

**Tips**:
- Track which question number you're on
- Show progress (e.g., "Question 2 of 5")
- Allow user to skip or quit

**Testing**: Bot should ask appropriate questions for the role

### Phase 4: Answer Evaluation (20 min)

**Goal**: Evaluate each answer and provide feedback

**What to build**:
1. After each answer, have AI evaluate it
2. Provide constructive feedback
3. Rate the answer (e.g., Good/Needs Work/Excellent)
4. Give tips for improvement

**Evaluation criteria**:
- Completeness
- Clarity
- Technical accuracy (if applicable)
- Communication skills

**Testing**: Bot should give helpful, specific feedback

### Phase 5: Interview Summary (10 min)

**Goal**: Provide overall summary at the end

**What to build**:
1. Track all Q&A pairs
2. At the end, generate an overall summary
3. Highlight strengths and areas for improvement
4. Provide a score or rating

**Testing**: Complete a full interview and verify summary is useful

## Code Structure Template

```python
import os
from openai import AzureOpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Azure OpenAI setup
endpoint = "https://foundry0012.cognitiveservices.azure.com/"
deployment = "gpt-4.1"
api_key = os.getenv("AZURE_API_KEY")
api_version = "2024-12-01-preview"

client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=api_key,
)

# Conversation history
conversation_history = []

# System prompt
system_prompt = """You are an experienced interviewer..."""

# Add system prompt to history
conversation_history.append({
    "role": "system",
    "content": system_prompt
})

# Main interview loop
def conduct_interview():
    # Step 1: Get job role
    # Step 2: Generate questions
    # Step 3: Ask questions one by one
    # Step 4: Evaluate answers
    # Step 5: Provide summary
    pass

# Helper function to send message and get response
def send_message(user_message):
    # Add user message to history
    conversation_history.append({
        "role": "user",
        "content": user_message
    })
    
    # Get AI response
    response = client.chat.completions.create(
        messages=conversation_history,
        model=deployment,
        max_tokens=500,
        temperature=0.7
    )
    
    # Extract and store assistant's response
    assistant_message = response.choices[0].message.content
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })
    
    return assistant_message

if __name__ == "__main__":
    conduct_interview()
```

## Key Concepts

### Conversation History

The `messages` array is the key to multi-turn conversations:

```python
messages = [
    {"role": "system", "content": "You are an interviewer"},
    {"role": "user", "content": "I want to practice for software engineer"},
    {"role": "assistant", "content": "Great! Let me ask you some questions..."},
    {"role": "user", "content": "My answer to question 1"},
    {"role": "assistant", "content": "Good answer! Here's feedback..."}
]
```

Each API call includes the ENTIRE history so the AI remembers context.

### Managing State

You can track interview progress with variables:

```python
current_question = 1
total_questions = 5
job_role = ""
answers = []  # Store all answers for final summary
```

### Evaluation Prompts

To get good feedback, be specific in your prompts:

```python
evaluation_prompt = f"""
Evaluate this interview answer on a scale of 1-5:
Question: {question}
Answer: {user_answer}

Provide:
1. Rating (1-5)
2. What was good
3. What could be improved
4. One specific tip
"""
```

## Testing Tips

1. **Test with different roles**: Try "software engineer", "teacher", "nurse"
2. **Test edge cases**: Empty answers, very long answers, "I don't know"
3. **Check conversation flow**: Does it feel natural?
4. **Verify feedback quality**: Is it helpful and specific?

## Enhancement Ideas

Once you have the basic version working:

1. **Save interview history** - Write to a JSON file
2. **Multiple difficulty levels** - Junior/Mid/Senior questions
3. **Timed responses** - Add time limits for pressure practice
4. **Voice mode** - Use speech-to-text for realistic practice
5. **Company-specific prep** - Ask about specific companies (Google, Amazon, etc.)

## Common Issues & Solutions

**Issue**: Bot forgets earlier parts of conversation
- **Solution**: Make sure you're appending ALL messages to `conversation_history`

**Issue**: Responses are too generic
- **Solution**: Make your system prompt more specific, include evaluation criteria

**Issue**: API calls are slow
- **Solution**: Lower `max_tokens`, use `temperature=0.5` for faster responses

**Issue**: Running out of context
- **Solution**: Limit to 5-7 questions, or summarize earlier parts

## Cost Estimate

- Single interview session (3 questions): ~$0.05-0.10
- 10 practice sessions: ~$0.50-1.00
- Very affordable for regular practice

## Security Notes

- Never commit your `.env` file
- Keep your API key private
- The `.gitignore` file protects sensitive data
- Rotate your API key if accidentally exposed

## Troubleshooting

**Bot doesn't remember context**
- Check that `conversation_history.append()` is called for both user and assistant messages

**API errors**
- Verify your `.env` file has the correct API key
- Check your Azure OpenAI quota and credits

**Empty responses**
- Ensure you press Enter twice after typing your answer
- Check that your answer isn't empty

## Learning Outcomes

After building this project, you understand:
- ✅ Multi-turn conversation management
- ✅ Maintaining state across API calls
- ✅ Structured prompting for different tasks
- ✅ Evaluation and feedback generation
- ✅ Building interactive CLI applications

## Related Projects

- [Code Comment Generator](https://github.com/james-no/code-comment-generator) - AI-powered code documentation

## License

MIT

## Author

James No - [GitHub](https://github.com/james-no)

---

**Ready to ace your next interview?** Run the bot and start practicing! 🚀
