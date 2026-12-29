import os

ENTRY = (
    'I set three alarms, slept through two, snoozed the third into Tuesday, '
    'and still texted my boss "traffic" from my own bed at 9:41.'
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
