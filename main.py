"""Write the bundled image to the make.fun program output."""

import argparse
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_IMAGE_BYTES = 1_048_576


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("/output/entry.png"))
    output = parser.parse_args().output
    image = Path(__file__).resolve().with_name("entry.png").read_bytes()
    if not image.startswith(PNG_SIGNATURE) or len(image) > MAX_IMAGE_BYTES:
        raise ValueError("The bundled PNG has an invalid signature or exceeds 1 MiB.")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(image)


if __name__ == "__main__":
    main()
