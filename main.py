import os


SENTENCE = (
    "I read your text, got distracted mid-reply, and my brain filed it under 'sent'; "
    "I've been waiting for your answer this whole time."
)


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    write_entry()
