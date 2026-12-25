import os

# One sentence, 197 characters: broth built in 15 min, miso-soy-mirin tare,
# fresh noodles timed at 90 sec, classic toppings, and the memorable trick
# of a frozen chili-crisp cube that melts into spicy oil as you eat.
ENTRY = (
    "Simmer 450ml chicken stock, shiitake, ginger, garlic 15 min, "
    "whisk in 1 tbsp miso, 2 tsp soy, 1 tsp mirin, cook 120g fresh "
    "ramen 90 sec, top with 6-min egg, scallion, nori, frozen chili-crisp cube."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
