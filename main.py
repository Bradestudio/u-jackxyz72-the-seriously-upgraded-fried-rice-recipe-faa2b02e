import os

# Smoky Garlic-Butter Gochujang Fried Rice: gochujang + browned garlic
# butter lift plain day-old rice into something smoky, savoury and
# beginner-proof. 998 characters, inside the 1-1000 gate.
RECIPE = (
    "Smoky Garlic-Butter Gochujang Fried Rice. Rice: 3 cups cold day-old "
    "jasmine rice. Sauce (whisk): 1 tbsp gochujang, 1 tbsp light soy, "
    "1 tsp dark soy, 1 tsp sesame oil, 1 tsp honey, 1/2 tsp rice vinegar. "
    "Protein: 150 g chicken or prawns. Veg: 1/2 cup peas, 1/2 cup carrot, "
    "3 spring onions. Egg: 2 eggs, beaten. Aromatics: 4 garlic cloves "
    "minced, 1 tbsp ginger, 1 tsp chilli flakes. Heat wok high 2 min until "
    "smoking. Add 1 tbsp oil; sear protein 2 min, remove. Add 1 tbsp "
    "butter; fry garlic, ginger, chilli 30 sec. Pour in egg, scramble "
    "30 sec. Add rice, peas, carrot; press flat, leave 1 min to char. "
    "Add sauce at the edges, toss hard 2 min. Return protein, fold in "
    "spring onions, 1 min. Variations: (1) kimchi + cubed tofu instead "
    "of chicken; (2) top with a fried egg and shallots. Tips: (1) cold "
    "day-old rice only, warm rice steams and clumps; (2) keep the wok "
    "ripping hot and let rice sit a full minute so it chars for smoky "
    "wok hei; (3) sauce at the edges, never on top, so grains fry, "
    "not soak."
)


def main():
    text = RECIPE.strip()
    if not text or len(text) > 1000:
        raise SystemExit("recipe failed gate check")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
