import os

CARD = """Cheese-Skirt Crispy Rice Rescue — serves 1, 11 minutes, one pan
Rescues soggy leftover rice: crisp cheese edges, jammy egg, chilli-soy heat.
Ingredients: 200g cold cooked rice, 40g grated cheese, 1 egg (55g), 10ml oil, 15ml soy sauce, 5ml vinegar, 2g chilli flakes, 2g sugar, 30g frozen peas, 1g black pepper.
Ratios: cheese:rice 1:5; sauce soy:vinegar 3:1 plus 2g sugar.
1. Stir soy, vinegar, sugar and chilli in a mug. (1 min, no heat)
2. Heat oil in a 24cm pan until shimmering. (1 min, high)
3. Press rice and peas into an even 1cm layer; do not stir. (4 min, high)
4. Scatter cheese to the pan edges so it melts past the rice into a skirt. (2 min, medium)
5. Crack the egg into a gap in the centre; lid on. (2 min, low) Whites set, yolk stays jammy.
6. Slide onto a plate skirt-side up; spoon sauce over. (1 min, off heat) Eat at once.
Pro tip: day-old rice crisps best — spread fresh hot rice on a plate 5 minutes first so it dries.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CARD)

if __name__ == "__main__":
    main()
