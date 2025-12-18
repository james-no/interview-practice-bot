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

# Conversation history - this is the KEY to multi-turn conversations
conversation_history = []

# System prompt - sets the AI's role and behavior
system_prompt = """You are an experienced professional interviewer. You will conduct a realistic 
interview practice session. Be professional, encouraging, and provide constructive feedback."""

# Add system prompt to history (only done once at the start)
conversation_history.append({
    "role": "system",
    "content": system_prompt
})

def send_message(user_message):
    """Send a message and get AI's response. This maintains conversation history."""
    # Add user's message to history
    conversation_history.append({
        "role": "user",
        "content": user_message
    })
    
    # Send entire conversation history to API
    response = client.chat.completions.create(
        messages=conversation_history,  # Entire history!
        model=deployment,
        max_tokens=500,
        temperature=0.7
    )
    
    # Extract AI's response
    assistant_message = response.choices[0].message.content
    
    # Add AI's response to history
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })
    
    return assistant_message

def conduct_interview():
    """Phase 2: Structured interview with role-based questions"""
    print("=== Interview Practice Bot ===")
    print("Practice your interview skills with AI feedback\n")
    
    # Step 1: Ask for job role
    print("Interviewer: Hello! What job role are you interviewing for?")
    print("(e.g., 'Software Engineer', 'Product Manager', 'Data Analyst')\n")
    
    job_role = input("You: ")
    
    if not job_role.strip():
        print("Please enter a job role to continue.")
        return
    
    # Step 2: Generate interview questions
    question_prompt = f"""I am interviewing for a {job_role} position. 
    Please generate exactly 3 interview questions that are relevant for this role.
    Number them 1, 2, 3 and make them progressively more challenging."""
    
    print("\n🤔 Preparing interview questions...\n")
    questions_response = send_message(question_prompt)
    print(f"Interviewer: {questions_response}\n")
    
    # Step 3: Ask questions one by one
    print("\nLet's begin! I'll ask you one question at a time.\n")
    
    for question_num in range(1, 4):
        print(f"--- Question {question_num} of 3 ---")
        ask_prompt = f"Please ask me question #{question_num} now. Just ask the question, nothing else."
        
        question = send_message(ask_prompt)
        print(f"Interviewer: {question}\n")
        
        # Get user's answer
        print("Your answer (press Enter twice when done):")
        answer_lines = []
        empty_count = 0
        while True:
            line = input()
            if line == "":
                empty_count += 1
                if empty_count == 2:
                    break
                answer_lines.append(line)
            else:
                empty_count = 0
                answer_lines.append(line)
        
        user_answer = "\n".join(answer_lines[:-1])
        
        if not user_answer.strip():
            print("You didn't provide an answer. Let's move on.\n")
            continue
        
        # Step 4: Get feedback on the answer
        feedback_prompt = f"""Please evaluate my answer to question #{question_num}.
        Provide:
        1. A rating (1-5 stars)
        2. What was good about my answer
        3. What could be improved
        4. One specific tip for next time
        
        Keep feedback concise and constructive."""
        
        # Add the user's answer to history
        conversation_history.append({
            "role": "user",
            "content": user_answer
        })
        
        print("\n💭 Evaluating your answer...\n")
        feedback = send_message(feedback_prompt)
        print(f"Interviewer: {feedback}\n")
        print("-" * 50 + "\n")
    
    # Step 5: Final summary
    print("\n=== Interview Complete! ===\n")
    summary_prompt = """Please provide a brief overall summary of my interview performance.
    Include:
    - Overall assessment
    - Key strengths
    - Areas to improve
    - Final encouragement"""
    
    print("📊 Generating final summary...\n")
    summary = send_message(summary_prompt)
    print(f"Interviewer: {summary}\n")
    print("\nGood luck with your real interview! 🚀\n")

def main():
    """Main entry point"""
    conduct_interview()

if __name__ == "__main__":
    main()
