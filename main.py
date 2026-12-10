#!/usr/bin/env python3
"""Assemble the pistachio-rose yeast ring recipe entry from named parts."""

import os


def build_entry() -> str:
    title = f"Pistachio-Rose Yeast Rings (12)"
    dough = f"Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g salt, 40g finely ground pistachio, 240ml whole milk (38°C), 2 eggs (100g), 60g soft butter, 1 tsp rosewater."
    glaze = f"Glaze: 150g icing sugar, 30ml milk, 1 tsp rosewater, pinch of salt; top with 30g chopped pistachios and 1 tsp dried rose petals."
    step1 = f"1. Whisk flour, sugar, yeast, salt and ground pistachio. Warm milk to 38°C; whisk in eggs and rosewater. Mix to a shaggy dough; rest 10 min."
    step2 = f"2. Knead in soft butter 8-10 min until smooth and a pinch stretches translucent. Cover; rise 60-75 min at 24-26°C until doubled."
    step3 = f"3. Roll 1.5cm thick; cut twelve 8cm rings with 3cm holes. Cover on floured parchment; proof 30-40 min until puffy and a dent springs back slowly."
    step4 = f"4. Heat 5cm neutral oil to 175°C. Fry 3-4 at a time, 60-75 sec per side until deep golden; hold oil 170-180°C. Drain on a rack 2 min."
    step5 = f"5. Whisk glaze until pourable; dip warm tops, sprinkle pistachios and rose petals. Set 10 min. Eat the same day."
    parts = [title, dough, glaze, step1, step2, step3, step4, step5]
    return "\n".join(parts)


def main() -> None:
    entry = build_entry()
    output = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if output.endswith(".txt"):
        path = output
    else:
        path = os.path.join(output, "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
