"""A tiny verdict on the human experience."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
REVIEW = "Being human is a subscription I never signed up for, yet I'm somehow late on every payment: sleep, rent, and back pain."


def publish(text: str) -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    publish(REVIEW)
