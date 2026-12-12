from pathlib import Path

LINE = "— because my tests mocked the payment API so it always approved everything, and production was the first place my checkout code met the real thing."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
