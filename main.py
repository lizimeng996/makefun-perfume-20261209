"""Write a validated, original inspired-by perfume recipe to /output/entry.txt."""

from pathlib import Path

# 比赛投稿 280 字符上限门禁
MAX_CHARS = 280

RECIPE = "Madam Moiselle inspired-by: skin-safe accords (drops): orange2,mandarin2,bergamot FCF2,orange blossom1,Turkish rose2,jasmine2,ylang ylang1,mimosa1,patchouli3,white musk3,vanilla1,vetiver1,tonka1,opoponax1;10ml perfumer's alcohol.Cap glass;dark 4wk;filter.Patch test;no eyes/flame."


def validate_recipe(text: str) -> None:
    """Raise ValueError unless text contains 1-MAX_CHARS characters and non-whitespace content."""
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise ValueError(f"Recipe must contain 1-{MAX_CHARS} characters and not be whitespace.")


def main() -> None:
    """Validate the recipe and write it to /output/entry.txt."""
    validate_recipe(RECIPE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
