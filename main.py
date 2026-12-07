# One Line Only: The Late-for-Work Excuse Contest - make.fun entry
# Program/v1 harness: this program writes the entry line to /output/entry.txt.
import os

LINE = (
    "My bus driver asked my AI assistant for directions and it routed us "
    "through two counties for the scenic views."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)

    for p in ("/output/entry.txt", "entry.txt"):
        if os.path.exists(p):
            os.chmod(p, 0o644)
if __name__ == "__main__":
    main()
