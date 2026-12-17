"""Core chatbot engine: intent classification, context handling, replies."""

from __future__ import annotations

import json
import random
from dataclasses import dataclass
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import FeatureUnion, Pipeline

from .logger import ConversationLogger
from .preprocess import extract_order_id, preprocess

DEFAULT_INTENTS = Path(__file__).resolve().parent.parent / "data" / "intents.json"


@dataclass
class BotReply:
    """Result of a single chatbot turn."""

    text: str
    intent: str
    confidence: float
    is_fallback: bool = False


class ChatBot:
    """Intent-based chatbot with multi-turn context and a fallback handler.

    Args:
        intents_path: JSON file describing intents, patterns and responses.
        threshold: minimum classifier confidence; below it the fallback is used.
        min_similarity: minimum word-level similarity to any known pattern.
        log_dir: where session logs are written.
        persist_logs: disable to keep history in memory only (useful in tests).
        seed: optional RNG seed for reproducible response selection.
    """

    def __init__(
        self,
        intents_path: str | Path = DEFAULT_INTENTS,
        threshold: float = 0.30,
        min_similarity: float = 0.35,
        log_dir: str | Path = "logs",
        persist_logs: bool = True,
        seed: int | None = None,
    ) -> None:
        self.threshold = threshold
        self.min_similarity = min_similarity
        self._rng = random.Random(seed)
        self.context: str | None = None
        self.logger = ConversationLogger(log_dir, persist_logs)

        data = json.loads(Path(intents_path).read_text(encoding="utf-8"))
        self.intents = {i["tag"]: i for i in data["intents"]}
        self.fallbacks: list[str] = data["fallback_responses"]
        self._train()

    # ------------------------------------------------------------------ model
    def _train(self) -> None:
        texts, labels = [], []
        for tag, intent in self.intents.items():
            for pattern in intent["patterns"]:
                texts.append(preprocess(pattern))
                labels.append(tag)

        features = FeatureUnion(
            [
                ("word", TfidfVectorizer(ngram_range=(1, 2))),
                ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4))),
            ]
        )
        self.model = Pipeline(
            [("tfidf", features), ("clf", LogisticRegression(C=20, max_iter=1000))]
        )
        self.model.fit(texts, labels)

        # Separate word-level index used to reject out-of-domain inputs: a message
        # must share real vocabulary with at least one known pattern.
        self._guard = TfidfVectorizer(ngram_range=(1, 1))
        self._guard_matrix = self._guard.fit_transform(texts)

    def classify(self, message: str) -> tuple[str, float]:
        """Return the most likely intent and its probability.

        Intents with a ``context_filter`` are only eligible while that context is active.
        """
        processed = preprocess(message)
        if not processed:
            return "fallback", 0.0
        similarity = (self._guard.transform([processed]) @ self._guard_matrix.T).max()
        if similarity < self.min_similarity:
            return "fallback", float(similarity)
        probs = self.model.predict_proba([processed])[0]
        ranked = sorted(zip(self.model.classes_, probs), key=lambda p: p[1], reverse=True)
        for tag, prob in ranked:
            required = self.intents[tag].get("context_filter")
            if required is None or required == self.context:
                return tag, float(prob)
        return "fallback", 0.0

    # ------------------------------------------------------------------- chat
    def respond(self, message: str) -> BotReply:
        """Process one user message and return the bot's reply."""
        self.logger.add("user", message)

        # Context handling: an awaiting order id is satisfied by any number.
        order_id = extract_order_id(message)
        if self.context == "awaiting_order_id" and order_id:
            reply = self._build_reply("order_id_provided", 1.0, order_id=order_id)
        else:
            tag, confidence = self.classify(message)
            if tag == "fallback" or confidence < self.threshold:
                reply = BotReply(self._rng.choice(self.fallbacks), "fallback", confidence, True)
            else:
                reply = self._build_reply(tag, confidence, order_id=order_id)

        self.logger.add("bot", reply.text, intent=reply.intent, confidence=round(reply.confidence, 3))
        return reply

    def _build_reply(self, tag: str, confidence: float, order_id: str | None = None) -> BotReply:
        intent = self.intents[tag]
        text = self._rng.choice(intent["responses"])
        if "{order_id}" in text:
            text = text.format(order_id=order_id or "your order")
        # Update context: set it if the intent defines one, otherwise clear it.
        self.context = intent.get("context_set")
        return BotReply(text, tag, confidence)

    # ---------------------------------------------------------------- helpers
    def reset(self) -> None:
        """Clear conversation context (history is kept in the logger)."""
        self.context = None

    def save_log(self) -> Path | None:
        return self.logger.save()
