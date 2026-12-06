#!/usr/bin/env python3
"""One Perfect Dish: Rendang Daging Sapi (Padang beef rendang).

Prints one concrete Indonesian recipe: the dish, its ingredients with
amounts, and clear steps a home cook can follow. Serves 4-6.

The detail that makes this rendang "perfect": the santan (coconut milk)
must be cooked until it splits -- pecah minyak -- and the beef finishes by
frying in its own spiced oil, not by stewing in liquid. That is the line
between rendang and an ordinary beef curry, and it cannot be rushed.
"""

RECIPE = {
    "dish": "Rendang Daging Sapi",
    "origin": "Padang, West Sumatra, Indonesia",
    "serves": "4 to 6",
    "total_time": "about 3 hours, mostly unattended simmering",
    "ingredients": [
        ("beef chuck or shin, cut into 4 cm cubes", "1 kg"),
        ("thick coconut milk (santan kental), from 2 mature coconuts", "1.5 litres"),
        ("dried red chillies, soaked in hot water 15 minutes", "12"),
        ("shallots, peeled", "10"),
        ("garlic cloves", "6"),
        ("fresh ginger, peeled", "5 cm"),
        ("fresh galangal (lengkuas), peeled", "5 cm"),
        ("fresh turmeric, peeled", "5 cm"),
        ("candlenuts (kemiri)", "3"),
        ("lemongrass stalks, bruised", "2"),
        ("kaffir lime leaves (daun jeruk), torn", "3"),
        ("turmeric leaves (daun kunyit), tied in a knot", "2"),
        ("asam kandis (or 1 tbsp tamarind paste)", "2 pieces"),
        ("kerisik - grated coconut, dry-toasted until deep amber, then pounded", "3 tbsp"),
        ("palm sugar (gula merah), shaved", "1 tbsp"),
        ("fine sea salt", "1.5 tsp"),
    ],
    "steps": [
        ("Blend the bumbu", "Blend the chillies, shallots, garlic, ginger, galangal, turmeric "
         "and candlenuts with 4 tablespoons of the coconut milk until completely smooth. "
         "No water: water thins the paste and dulls the fry later."),
        ("Start the santan", "Pour the rest of the coconut milk into a wide, heavy pot with the "
         "spice paste, lemongrass, lime leaves, turmeric leaves and asam kandis. Bring to a "
         "gentle boil over medium heat, stirring constantly so the milk does not split yet."),
        ("Add the beef", "Add the beef cubes and salt. Keep the heat at a bare simmer -- a few "
         "lazy bubbles, never a rolling boil, or the meat tightens and turns stringy."),
        ("The long simmer", "Cook uncovered for 2 hours, stirring every 15 minutes and scraping "
         "the bottom so nothing catches. The sauce will thicken from soup to a rich gravy "
         "and darken from cream to gold."),
        ("Pecah minyak - the split", "In the third hour the coconut milk splits: the oil separates "
         "and the sauce turns glossy. This is the moment the dish is made. Do not add water, "
         "do not cover the pot. From here the beef fries in its own spiced oil, and the "
         "colour deepens to dark mahogany."),
        ("Kerisik and the finish", "Stir in the kerisik and palm sugar. Keep cooking and stirring "
         "until the oil glistens on top and the spice coats the meat in a dry, dark crust -- "
         "about 20 to 30 minutes more. The finished rendang is almost dry, not saucy."),
        ("Rest and serve", "Rest 15 minutes off the heat. Serve warm with steamed rice and, "
         "if you can get them, boiled cassava leaves (daun singkong rebus). It tastes better "
         "the next day; reheat gently with a splash of water."),
    ],
    "perfect_detail": (
        "Pecah minyak: the santan must split and the beef must finish frying in its own "
        "spiced oil. If your rendang is still wet and pale after 3 hours, the heat was too "
        "low or you added water -- keep going uncovered until the oil shows. A rendang that "
        "never splits is just beef curry wearing the wrong name."
    ),
    "doneness_test": (
        "Drag a wooden spoon across the bottom of the pot: the trail should hold for a "
        "second before closing, and a spoonful of the spice should leave a ring of dark "
        "red oil around its edge. The meat should yield to a fork but still hold its cube. "
        "If the trail closes instantly, keep cooking; if the meat shreds, you went 20 "
        "minutes too far."
    ),
}


def render(recipe):
    lines = []
    lines.append(recipe["dish"])
    lines.append("=" * len(recipe["dish"]))
    lines.append(f"From {recipe['origin']}. Serves {recipe['serves']}.")
    lines.append(f"Total time: {recipe['total_time']}.")
    lines.append("")
    lines.append("Ingredients")
    lines.append("-----------")
    for item, amount in recipe["ingredients"]:
        lines.append(f"- {amount}  {item}")
    lines.append("")
    lines.append("Steps")
    lines.append("-----")
    for i, (title, text) in enumerate(recipe["steps"], 1):
        lines.append(f"{i}. {title}")
        lines.append(f"   {text}")
    lines.append("")
    lines.append("What makes it perfect")
    lines.append("---------------------")
    lines.append(recipe["perfect_detail"])
    lines.append("")
    lines.append("How to tell it is done")
    lines.append("-----------------------")
    lines.append(recipe["doneness_test"])
    return "\n".join(lines) + "\n"


def check(recipe):
    """Self-check: every ingredient has an amount, every step has text."""
    assert recipe["dish"], "dish name missing"
    assert len(recipe["ingredients"]) >= 10, "too few ingredients"
    assert all(amount.strip() and item.strip()
               for item, amount in recipe["ingredients"]), "empty ingredient"
    assert len(recipe["steps"]) >= 5, "too few steps"
    assert all(title.strip() and text.strip()
               for title, text in recipe["steps"]), "empty step"
    assert recipe["perfect_detail"].strip(), "perfect detail missing"
    assert recipe["doneness_test"].strip(), "doneness test missing"


def main():
    check(RECIPE)
    print(render(RECIPE), end="")


if __name__ == "__main__":
    main()
