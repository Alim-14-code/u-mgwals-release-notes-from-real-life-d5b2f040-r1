import os

# Release Notes From Real Life — one brutally honest changelog line (<=160 chars).
# Habit: the nightly "I'll go to bed early tonight" promise. Twist lands last.
ENTRY = "v1.9.0: Deprecated the 'I'll go to bed early tonight' setting. It never shipped. (BUG-0317)"

def main():
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
