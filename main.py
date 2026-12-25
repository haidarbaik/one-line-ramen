import os

ENTRY = (
    "Whisk 2 tbsp tahini, 1 tbsp miso, 1 tbsp soy and chili crisp in the bowl, "
    "add 400ml hot chicken stock, fresh ramen boiled 90 seconds, a 6-minute egg, "
    "scallions and corn: creamy, no long simmer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
