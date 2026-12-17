# Sample Conversations

_Generated with `python scripts/generate_sample_conversations.py`._

## Order tracking (multi-turn context)

```text
You : hi
Aria: Hi there! What can I do for you?   [intent=greeting, confidence=0.94]
You : where is my order
Aria: Happy to check on that. Please send me your order number (for example, 48213).   [intent=order_status, confidence=0.95]
You : it's 48213
Aria: Thanks! I found order 48213: it has shipped and should arrive within 2-4 business days. A tracking link was emailed to you.   [intent=order_id_provided, confidence=1.00]
You : thanks
Aria: Anytime! Is there anything else I can do?   [intent=thanks, confidence=0.99]
```

## Returns and shipping

```text
You : what's your return policy?
Aria: You can return any item within 30 days for a full refund. Start a return from 'My Orders'. Refunds reach your original payment method in 5-7 business days after we receive the item.   [intent=refund, confidence=0.69]
You : and how long does delivery take?
Aria: Standard shipping takes 3-5 business days ($4.99, free over $50). Express takes 1-2 business days ($14.99). We ship to 40+ countries; international delivery takes 7-14 days.   [intent=shipping, confidence=0.89]
You : bye
Aria: Thanks for chatting. See you soon!   [intent=goodbye, confidence=0.92]
```

## Fallback handling

```text
You : what is the capital of France?
Aria: I'm not sure how to help with that yet. Try asking about orders, refunds, shipping or pricing, or type 'human' to reach an agent.   [intent=fallback, confidence=0.28]
You : can i pay with paypal
Aria: We accept Visa, Mastercard, American Express, PayPal, Apple Pay and Google Pay. Bank transfer is available for Business plans.   [intent=payment_methods, confidence=0.95]
```
