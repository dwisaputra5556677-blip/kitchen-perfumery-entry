import os

ENTRY = """Kitchen Bleu - DIY inspired-by, not Chanel's original formula.
Makes 100 g: 20 g concentrate + 80 g perfumer's ethanol.
Top: lemon 4.0 g, mint 1.0 g.
Heart: grapefruit 3.5 g, ginger 1.5 g.
Base: cedarwood 4.0 g, sandalwood 4.0 g, incense 2.0 g.
Total oils: 20.0 g, easy on a 0.1 g kitchen scale.
Method: weigh base oils in glass and stir, add ginger and grapefruit, stir, then lemon and mint last to keep them bright. Add ethanol slowly, stir until clear, funnel into a dark spray bottle, seal and label the date.
Maceration: store cool, dark and upright 2-4 weeks, shake daily; woods and incense round out the citrus. Filter if cloudy.
Safety: dilute a drop, patch test a little on the inner arm, wait 24 hours; stop if red or itchy. Keep from eyes and flame."""


def validate():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert "http" not in ENTRY.lower()
    assert "patch" in ENTRY.lower()
    assert "macerat" in ENTRY.lower()


def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
