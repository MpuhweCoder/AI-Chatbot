import pytest

from chatbot import ChatBot


@pytest.fixture()
def bot():
    return ChatBot(persist_logs=False, seed=1)


# (user input, expected intent) - 24 diverse inputs, none copied verbatim from the training patterns.
CASES = [
    ("hello!", "greeting"),
    ("Hey, good afternoon", "greeting"),
    ("ok bye now", "goodbye"),
    ("thank you so much", "thanks"),
    ("who made you?", "about_bot"),
    ("what hours are you open on saturdays", "opening_hours"),
    ("how much do your subscriptions cost", "pricing"),
    ("is there any free tier", "pricing"),
    ("where's my package", "order_status"),
    ("how many days for delivery", "shipping"),
    ("do you deliver abroad", "shipping"),
    ("i would like to send this back and get a refund", "refund"),
    ("what is your returns policy", "refund"),
    ("i can't sign in to my account", "account_help"),
    ("how do i reset my password", "account_help"),
    ("can i use paypal", "payment_methods"),
    ("do you accept visa", "payment_methods"),
    ("let me talk to a real person", "contact_human"),
    ("my item arrived broken", "complaint"),
    ("this service is terrible", "complaint"),
    ("are you a bot?", "about_bot"),
    ("see you tomorrow", "goodbye"),
    ("good morning", "greeting"),
    ("thanks, that helped", "thanks"),
]


@pytest.mark.parametrize("text,expected", CASES)
def test_intent_recognition(bot, text, expected):
    assert bot.respond(text).intent == expected


@pytest.mark.parametrize("text", ["asdfgh qwerty", "what is the capital of france", "", "   ", "!!!???"])
def test_fallback_for_unknown_input(bot, text):
    reply = bot.respond(text or " ")
    assert reply.is_fallback
    assert reply.intent == "fallback"


def test_multi_turn_order_context(bot):
    first = bot.respond("where is my order")
    assert first.intent == "order_status"
    assert bot.context == "awaiting_order_id"

    second = bot.respond("it's 48213")
    assert second.intent == "order_id_provided"
    assert "48213" in second.text
    assert bot.context is None


def test_order_id_intent_not_triggered_without_context(bot):
    reply = bot.respond("order 48213")
    assert reply.intent != "order_id_provided"


def test_history_is_logged(bot):
    bot.respond("hello")
    bot.respond("bye")
    roles = [entry["role"] for entry in bot.logger.history]
    assert roles == ["user", "bot", "user", "bot"]


def test_log_file_written(tmp_path):
    bot = ChatBot(log_dir=tmp_path)
    bot.respond("hello")
    path = bot.save_log()
    assert path is not None and path.exists()


def test_at_least_ten_intents(bot):
    assert len(bot.intents) >= 10
