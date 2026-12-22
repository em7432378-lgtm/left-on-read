import os

SENTENCE = 'I read it, drafted 47 replies in my head, and somehow my brain filed that under "sent."'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
