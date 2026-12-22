import os

SENTENCE = (
    "I read your text, got distracted mid-reply, and my brain filed the draft under 'sent'; "
    "I've been politely waiting for your answer ever since."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
