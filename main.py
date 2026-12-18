import os

CARD = """Midnight Sardine Lemon Pasta, Crispy Crumbs
Serves 1 | 12 min | 1 pot + 1 pan

Ingredients
100g spaghetti; 1 tsp salt
1 tin sardines in oil, 90-120g, oil kept
30g stale breadcrumbs (1 slice)
2 garlic cloves, sliced thin
1/2 tsp chilli flakes; black pepper
1 tbsp lemon juice (or 2 tsp vinegar)

Method
1. Boil salted water; cook pasta 1 min shy of packet.
2. Medium pan: fry crumbs in 1 tbsp sardine oil, 3-4 min, deep gold; set aside.
3. Low heat, same pan: garlic + chilli in remaining oil, 1 min, pale not brown.
4. Add sardines: mash half into sauce, keep half chunky; warm 1 min.
5. Save 150ml pasta water, drain. Toss pasta + 100ml water in pan, medium, 1 min, glossy.
6. Off heat: lemon, pepper, taste salt. Serve, crumbs on top.

Pro tip: Crumbs in sardine oil, added last, stay crisp and season every bite; lemon off heat stays bright, not bitter.
"""

def main():
    assert 600 <= len(CARD) <= 950, len(CARD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CARD)

if __name__ == "__main__":
    main()
