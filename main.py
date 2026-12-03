import os

ENTRY = """DORM GOLDEN SKILLET — 10-min, 1 pan

You need:
- 2 eggs
- 100g Greek yogurt
- 40g oats
- 80g frozen mixed veg (peas/corn)
- 1 slice bread
- 20g grated cheese
- 1 tsp butter or oil, salt, pepper, garlic powder, chili flakes

1. Melt butter in a pan on medium. Add frozen veg, cook 2 min until steaming.
2. Stir in oats + 80ml water. Cook 2 min, stirring, until thick. Season with salt, pepper, garlic powder.
3. Push mix to one side. Crack in eggs, scramble 2 min until just set and glossy.
4. Toast bread while eggs finish. Take pan off heat, fold in yogurt and cheese until creamy.
5. Pile onto toast, scatter chili flakes. Eat straight away.

Protein ~30g per serving (rough: eggs ~12g + yogurt ~10g + oats/cheese ~8g).

Cheesy, savoury and soft with sweet pops of veg — proper comfort before a 9am lecture."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
