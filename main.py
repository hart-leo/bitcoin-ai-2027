import os

LINE = (
    "By end-2027, I'd bet an AI agent publicly loses real Bitcoin to a "
    "prompt injection, and exchanges sell 'agent-proof' wallets before "
    "Bitcoin tops $200k."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
