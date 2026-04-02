"""
Rule-Based Chatbot
A simple conversational chatbot using dictionary-based pattern matching.
"""

import random

# ─── Response Dictionary ──────────────────────────────────────────────────────

RESPONSES = {
    # Greetings
    "hi": [
        "Hey there! 👋 How can I help you today?",
        "Hi! Great to see you. What's on your mind?",
        "Hello! I'm here and ready to chat!",
    ],
    "hello": [
        "Hello! Welcome! How can I assist you?",
        "Hey! Nice to meet you. What can I do for you?",
        "Hi there! What brings you here today?",
    ],
    "hey": [
        "Hey! What's up?",
        "Hey there! How's it going?",
        "Yo! What can I help you with?",
    ],
    "good morning": [
        "Good morning! ☀️ Hope you have a wonderful day ahead!",
        "Morning! Ready to take on the day?",
    ],
    "good evening": [
        "Good evening! 🌙 How was your day?",
        "Evening! Hope your day went well.",
    ],

    # Identity
    "what is your name": [
        "I'm RuleBot — a rule-based chatbot built with Python! 🤖",
        "You can call me RuleBot. Nice to meet you!",
    ],
    "what's your name": [
        "I'm RuleBot! A friendly Python-powered chatbot.",
    ],
    "who are you": [
        "I'm RuleBot, a simple rule-based chatbot. I respond to predefined patterns — no ML involved!",
        "I'm a rule-based chatbot. Think of me as a very organised FAQ system with personality 😄",
    ],
    "who made you": [
        "I was crafted with Python using if-else logic and dictionaries. No fancy AI here!",
        "A developer built me using pure Python rule-based logic.",
    ],

    # Status
    "how are you": [
        "I'm doing great, thanks for asking! 😊 How about you?",
        "Functioning perfectly! All my rules are in order. How are you?",
        "Never better! I love answering questions. What can I help with?",
    ],
    "how are you doing": [
        "Doing wonderful! Ready to help. What's on your mind?",
        "All systems go! How can I assist?",
    ],
    "are you okay": [
        "Totally fine, thank you! Just waiting to be helpful 😄",
        "Yes! Perfectly operational. What do you need?",
    ],

    # Capabilities
    "what can you do": [
        "I can:\n  • Greet you and make small talk\n  • Answer basic questions about myself\n  • Tell jokes and fun facts\n  • Give you the time & date\n  • Respond to common FAQs\n\nJust type a message and I'll do my best!",
    ],
    "help": [
        "Sure! You can ask me things like:\n  → 'What is your name?'\n  → 'How are you?'\n  → 'Tell me a joke'\n  → 'What is Python?'\n  → 'What time is it?'\n\nType 'bye' or 'exit' to end the chat.",
    ],
    "what do you know": [
        "I know quite a bit about myself, can chat about Python, tell jokes, and answer common FAQs. Ask away!",
    ],

    # Farewells
    "bye": ["Goodbye! 👋 Have a fantastic day!", "See you later! Take care!", "Bye! Come back anytime 😊"],
    "goodbye": ["Goodbye! It was great chatting with you!", "Take care! 👋"],
    "see you": ["See you! Don't be a stranger 😄", "Until next time! Bye!"],
    "take care": ["You too! Take care and stay awesome! ✨"],

    # Thanks
    "thank you": ["You're very welcome! 😊", "Happy to help!", "Anytime! That's what I'm here for."],
    "thanks": ["No problem!", "Glad I could help! 🎉", "You're welcome!"],
    "awesome": ["Glad you think so! 😄", "Thanks! You're pretty awesome too!"],
    "cool": ["Right? 😎", "Agreed! Pretty cool stuff."],

    # FAQs — Python
    "what is python": [
        "Python is a high-level, general-purpose programming language known for its clean syntax and readability. "
        "Created by Guido van Rossum in 1991, it's widely used in web dev, data science, AI, and automation!",
    ],
    "what is programming": [
        "Programming is the process of giving instructions to a computer to perform tasks. "
        "You write code in a language like Python, and the computer executes it step by step.",
    ],
    "what is a chatbot": [
        "A chatbot is a software program that simulates conversation with users. "
        "I'm a rule-based chatbot — I match your input against predefined patterns to generate responses. "
        "More advanced chatbots use machine learning and NLP.",
    ],

    # Fun
    "tell me a joke": [
        "Why do programmers prefer dark mode?\nBecause light attracts bugs! 🐛😂",
        "Why did the programmer quit his job?\nBecause he didn't get arrays! 😄",
        "How many programmers does it take to change a lightbulb?\nNone — that's a hardware problem! 💡",
        "What do you call a programmer from Finland?\nNerd. 😁",
    ],
    "joke": [
        "Here's one: Why is Python the best snake?\nBecause it never bites — it just loops forever! 🐍😂",
        "I asked my computer for a joke... it crashed. Classic timing! 💻",
    ],
    "fun fact": [
        "🤓 Fun fact: Python was named after Monty Python's Flying Circus, not the snake!",
        "🤓 Fun fact: The first computer bug was an actual bug — a moth found in a Harvard computer in 1947.",
        "🤓 Fun fact: There are more possible iterations of a game of chess than atoms in the observable universe.",
    ],

    # Date & Time
    "what time is it": [
        None,  # handled dynamically
    ],
    "what is the date": [
        None,  # handled dynamically
    ],
    "what day is it": [
        None,  # handled dynamically
    ],

    # Affirmations
    "yes": ["Got it! 👍", "Understood!", "Alright then!"],
    "no": ["No worries!", "That's fine too.", "Okay, no problem!"],
    "okay": ["Great!", "Sounds good!", "Alright!"],
    "ok": ["👍", "Alright!", "Got it!"],
}

# ─── Fallback Responses ───────────────────────────────────────────────────────

FALLBACKS = [
    "Hmm, I don't quite understand that. Try asking something else!",
    "I'm not sure about that one. Type 'help' to see what I can do.",
    "That's outside my rulebook! Can you rephrase or ask something different?",
    "I didn't catch that. I'm a simple rule-based bot — try 'help' for ideas!",
    "🤔 Not sure how to respond to that. Ask me something else?",
]

# ─── Core Logic ───────────────────────────────────────────────────────────────

def get_response(user_input: str) -> str:
    """Return a response for the given user input."""
    import datetime

    text = user_input.lower().strip().rstrip("?!.")

    # Dynamic time/date responses
    now = datetime.datetime.now()
    if any(k in text for k in ["what time", "current time", "time is it", "time now"]):
        return f"🕐 It's currently {now.strftime('%I:%M %p')} on {now.strftime('%A, %B %d, %Y')}."
    if any(k in text for k in ["what date", "today's date", "date today", "what day"]):
        return f"📅 Today is {now.strftime('%A, %B %d, %Y')}."

    # Exit signals
    if text in ("bye", "goodbye", "exit", "quit"):
        return "EXIT"

    # Direct match
    if text in RESPONSES:
        response = random.choice(RESPONSES[text])
        if response is None:
            return random.choice(FALLBACKS)
        return response

    # Partial keyword matching
    for key, replies in RESPONSES.items():
        if key in text or text in key:
            response = random.choice(replies)
            if response is not None:
                return response

    return random.choice(FALLBACKS)


def run_chatbot():
    """Run the chatbot in a terminal loop."""
    print("=" * 55)
    print("  🤖 RuleBot — Rule-Based Python Chatbot")
    print("=" * 55)
    print("  Type 'help' for a list of things I can do.")
    print("  Type 'bye' or 'exit' to quit.")
    print("-" * 55)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nRuleBot: Caught an interrupt. Goodbye! 👋")
            break

        if not user_input:
            print("RuleBot: (Please type something!)")
            continue

        response = get_response(user_input)

        if response == "EXIT":
            farewell = random.choice(RESPONSES.get("bye", ["Goodbye!"]))
            print(f"RuleBot: {farewell}")
            break

        print(f"RuleBot: {response}")


# ─── Entry Point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    run_chatbot()
