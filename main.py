import os

LINE = "I didn't oversleep; my bed staged a hostage negotiation and the pillow made a very convincing case."
LIMIT = 120

def main():
    assert len(LINE) <= LIMIT, f"Line is {len(LINE)} chars, limit is {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
    # Overslept excuse entry for make.fun.
    # The line above is final and must not be reworded.
