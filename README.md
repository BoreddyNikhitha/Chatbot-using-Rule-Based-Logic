# RuleBot — Rule-Based Python Chatbot

A lightweight, rule-based conversational chatbot built entirely in Python using dictionary-based pattern matching. No machine learning, no external AI APIs — just clean logic.

---

## Features

- Responds to greetings: `hi`, `hello`, `hey`, `good morning`, `good evening`
- Answers identity questions: name, who made you, what you are
- Handles status queries: "how are you?", "are you okay?"
- Lists its own capabilities via `help` or "what can you do?"
- Tells jokes and fun facts on request
- Returns live time and date dynamically
- Answers common FAQs about Python, programming, and chatbots
- Randomised responses — multiple replies per input for variety
- Fallback responses for unrecognised input
- Runs in a continuous loop until the user types `bye` or `exit`
- Case-insensitive input matching (all input lowercased before matching)

---

## Project Structure

```
rulebot/
├── chatbot.py      # Main chatbot script — run this to start the bot
└── README.md       # This file
```

---

## How It Works

### Architecture

The chatbot uses a two-layer matching system:

1. **Exact match** — checks if the cleaned input is a direct key in the `RESPONSES` dictionary
2. **Partial match** — if no exact match, checks whether any key is a substring of the input (or vice versa)
3. **Dynamic responses** — time and date queries bypass the dictionary and use `datetime.datetime.now()`
4. **Fallback** — if nothing matches, a random message from `FALLBACKS` is returned

### Response Dictionary

```python
RESPONSES = {
    "hi": [
        "Hey there! How can I help you today?",
        "Hi! Great to see you.",
    ],
    "what is python": [
        "Python is a high-level programming language ...",
    ],
    # ... more entries
}
```

Each key maps to a list of strings. Responses are selected with `random.choice()`, so the bot feels less repetitive.

### Conversation Loop

```python
while True:
    user_input = input("You: ").strip()
    response = get_response(user_input)
    if response == "EXIT":
        break
    print(f"RuleBot: {response}")
```

---

## Getting Started

### Requirements

- Python 3.6 or higher
- No external libraries needed (uses only the standard library)

### Running the Chatbot

```bash
python chatbot.py
```

### Example Session

```
═══════════════════════════════════════════════════════
  🤖 RuleBot — Rule-Based Python Chatbot
═══════════════════════════════════════════════════════
  Type 'help' for a list of things I can do.
  Type 'bye' or 'exit' to quit.
───────────────────────────────────────────────────────

You: hello
RuleBot: Hello! Welcome! How can I assist you?

You: what is your name?
RuleBot: I'm RuleBot — a rule-based chatbot built with Python!

You: tell me a joke
RuleBot: Why do programmers prefer dark mode?
         Because light attracts bugs!

You: what time is it?
RuleBot: It's currently 02:45 PM on Thursday, April 02, 2026.

You: bye
RuleBot: Goodbye! Have a fantastic day!
```

---

## Supported Inputs

| Category | Example Inputs |
|---|---|
| Greetings | `hi`, `hello`, `hey`, `good morning` |
| Identity | `what is your name`, `who are you`, `who made you` |
| Status | `how are you`, `how are you doing` |
| Capabilities | `what can you do`, `help` |
| FAQs | `what is python`, `what is a chatbot`, `what is programming` |
| Fun | `tell me a joke`, `joke`, `fun fact` |
| Time & Date | `what time is it`, `what is the date`, `what day is it` |
| Farewells | `bye`, `goodbye`, `see you` |
| Thanks | `thank you`, `thanks` |

---

## Extending the Bot

### Adding a New Response

Open `chatbot.py` and add a new entry to the `RESPONSES` dictionary:

```python
"what is your favourite language": [
    "Python, obviously! No bias here 🐍",
    "Has to be Python — clean, readable, and powerful.",
],
```

### Adding More Fallbacks

Add strings to the `FALLBACKS` list:

```python
FALLBACKS = [
    "Hmm, I don't quite understand that.",
    "Your new fallback message here.",
    # ...
]
```

### Adding Dynamic Responses

For responses that need live data, add a condition inside `get_response()` before the dictionary lookup:

```python
if "weather" in text:
    return "I can't check the weather yet, but it's always sunny in Python land!"
```

---

## Design Decisions

**Why a dictionary?** Dictionaries make it easy to add, remove, and read rules at a glance. The mapping from input pattern → response list is explicit and maintainable.

**Why lists of responses?** A single fixed reply per input feels robotic. Lists with `random.choice()` add variety without any added complexity.

**Why partial matching?** Users rarely type the exact key. Substring matching ("what is your name?" matches key `"what is your name"`) makes the bot far more forgiving without requiring regex.

**Why no ML?** This project demonstrates that a useful, pleasant chatbot can be built with pure logic. It's also fully transparent — every possible response is visible in the source code.

---

## Limitations

- No context memory — each message is processed independently
- No spelling correction or fuzzy matching
- Vocabulary is limited to predefined keys
- Cannot handle multi-turn conversations (e.g., follow-up questions)

These are expected constraints of a rule-based system. For context-aware conversation, consider integrating an NLP library like `spaCy` or a language model API.

---

## License

This project is released for educational purposes. Feel free to use and modify it.
