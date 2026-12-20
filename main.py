import os

ENTRY = (
    "Swirl in one spoonful of chili crisp: its crunchy garlic, shallots "
    "and Sichuan pepper turn plain broth glossy, fiery and fragrant, "
    "clinging to every springy strand."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
