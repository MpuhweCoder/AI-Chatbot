# Aria - Customer-Support Chatbot

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Tests](https://img.shields.io/badge/tests-pytest-informational)

Aria is an intent-based customer-support chatbot built with Python and scikit-learn. It provides a Tkinter desktop chat window and a command-line interface.

## Features

- 14 customer-support intents with sample utterances and responses.
- Text normalization and lightweight stemming.
- Intent classification using word- and character-level TF-IDF features with logistic regression.
- Confidence and similarity checks with fallback responses for unknown input.
- Context-aware order tracking: ask for an order status, then provide an order number.
- Conversation history saved as JSON when the desktop window closes or the CLI session ends.
- 24 varied example inputs covered by automated intent-recognition tests.

## Project Structure

```text
ai-chatbot/
├── chatbot/            Chatbot engine, preprocessing, and logging
├── data/intents.json   Intent patterns and responses
├── docs/               Intent reference and sample conversations
├── scripts/            Documentation generators
├── tests/              Automated tests
├── app.py              Tkinter desktop application
└── cli.py              Command-line application
```

## Requirements

- Python 3.10 or later.
- Tkinter for the desktop interface (usually included with Python; some Linux distributions package it separately).

## Setup

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### macOS and Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

### Desktop Application

Start the Tkinter desktop application:

```bash
python app.py
```

### Command-Line Interface

Start the command-line chatbot:

```bash
python cli.py
```

Enter `exit`, `quit`, or `bye` to end the conversation.

## Run Tests

Install the development dependencies and run the test suite:

```bash
pip install -r requirements-dev.txt
pytest
```

The tests cover 24 varied intent inputs, fallback cases, multi-turn order context, conversation history, and log-file creation.

## How It Works

1. Intent patterns in `data/intents.json` are preprocessed and used to train a TF-IDF and logistic-regression classifier when the chatbot starts.
2. A word-level similarity guard rejects clearly unrelated messages, while a confidence threshold selects fallback responses when the match is uncertain.
3. Context filters enable follow-up conversations, such as supplying an order number after asking to track an order.
4. The selected intent provides a configured response, and the conversation is recorded in session history.

## Intents and Sample Conversations

The supported intents and example triggers are documented in [`docs/INTENTS.md`](https://github.com/MpuhweCoder/AI-Chatbot/blob/main/docs/INTENTS.md).

Example dialogues are available in [`docs/SAMPLE_CONVERSATIONS.md`](https://github.com/MpuhweCoder/AI-Chatbot/blob/main/docs/SAMPLE_CONVERSATIONS.md).

### Customizing Intents

To add or modify an intent, edit `data/intents.json` with:

- A unique `tag`.
- Sample `patterns`.
- One or more `responses`.

Use `context_set` and `context_filter` to create multi-turn conversations.

After updating the dataset, regenerate the intent reference:

```bash
python scripts/generate_intent_docs.py
```

## Conversation Logs

The desktop and CLI interfaces save conversations to:

```text
logs/session_<timestamp>.json
```

The log directory is created automatically when needed.

## Known Limitations

Order lookup is simulated. The chatbot does not currently connect to a real order-management service.

## Requirements and Deliverable Check

| Requirement | Status |
|---|---|
| At least 10 intents with responses | Complete: 14 intents |
| Natural-language input processing and intent recognition | Complete: preprocessing, TF-IDF, and logistic regression |
| Context-aware multi-turn conversation | Complete: order-status follow-up flow |
| Fallback for unrecognized input | Complete: similarity and confidence checks |
| Chat interface | Complete: Tkinter desktop UI and CLI |
| Session conversation logging | Complete: JSON logs saved on exit |
| Test at least 20 diverse inputs | Complete: 24 varied inputs tested |
| Document intents and commands | Complete: intent reference, sample conversations, and run commands |
| Source code, intent dataset, and README | Complete |
| Demo video or screenshots | Not yet included in the repository |

## License

This project is licensed under the MIT License. See [`LICENSE`](https://github.com/MpuhweCoder/AI-Chatbot/blob/main/LICENSE).
