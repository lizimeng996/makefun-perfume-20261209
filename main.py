"""Write a validated, original inspired-by perfume recipe to /output/entry.txt."""

from pathlib import Path

RECIPE = "Madam Moiselle inspired-by: skin-safe accords (drops): orange2,mandarin2,bergamot FCF2,orange blossom1,Turkish rose2,jasmine2,ylang ylang1,mimosa1,patchouli3,white musk3,vanilla1,vetiver1,tonka1,opoponax1;10ml perfumer's alcohol.Cap glass;dark 4wk;filter.Patch test;no eyes/flame."


def main() -> None:
    if not 1 <= len(RECIPE) <= 280 or not RECIPE.strip():
        raise SystemExit("Error: recipe must contain 1-280 characters and not be whitespace.")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
