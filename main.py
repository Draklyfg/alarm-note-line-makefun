# Writes the single excuse-note line to entry.txt.
import os

ENTRY = "I rang at 6:45; he hit snooze, hugged me like a pillow, and whispered 'five more minutes,' so I clocked out as his accomplice."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
