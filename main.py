import os

ENTRY = """1. Kill the heat, lid on, rest 2 minutes; never stir or scrape, or char climbs.
2. Spoon only pale top rice into a bowl; stop above crust and browned grains.
3. Lay a white bread slice on top, cover 5 minutes to absorb scorched smell; discard it, fluff gently, add no water."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
