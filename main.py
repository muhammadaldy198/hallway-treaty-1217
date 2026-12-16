"""Write the one-line 3 A.M. cat text to the output folder."""

import os

TEXT = (
    "3:11. traded your left AirPod to the neighbor's dog to get "
    "past the vacuum. he wanted both; i saved you one."
)


def main():
    assert 1 <= len(TEXT) <= 120
    assert "\n" not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
