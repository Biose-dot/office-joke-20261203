import os

ENTRY = "I asked for a raise and my boss gave me a standing desk, so now I can watch my career go nowhere on my feet."


# Menulis ENTRY (108 karakter, gate 1-200) ke entry.txt di MAKEFUN_OUTPUT_DIR (default /output).
def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
