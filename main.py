import os

ENTRY = (
    "One egg, hot pan, a splash of soy sauce: the edges frizzle dark "
    "and lacy, the yolk stays runny gold — salty, savory, two-minute "
    "midnight noodles for breakfast."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
