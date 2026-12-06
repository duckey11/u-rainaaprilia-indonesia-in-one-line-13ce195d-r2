# makefun anchor aa59de5b188db44ed55286390104ac6a84338e11 round 34585291
import os

ENTRY = "In Indonesia's Raja Ampat, float face-down in turquoise water as coral gardens and clownfish drift beneath you, then surface to a sunset that makes the flight feel worth every mile."


def main():
    os.umask(0o022)
    output_dir = "/output"
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
