from pathlib import Path

LINE = "— because my tests mocked Stripe as an API that always says yes; at 3:12 a.m., in front of Finance, production introduced my checkout code to the real Stripe, which said no."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
