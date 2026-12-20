"""Extract the RSD dataset archive into data/ and verify every file.

Usage: python scripts/prepare_data.py path/to/rsd-dataset.zip
"""

import hashlib
import sys
import zipfile
from pathlib import Path

SHA256 = {
    "development.csv": "1665e566f9f98faca9d779ed495b477cc8d8c58f090addd0632a6f3db7546bd4",
    "evaluation.csv": "6b31fc04fec167f3a4e227d7fe79cb51e6d48dfdbc5c01972a33350aff1cbd2e",
    "sample_submission.csv": "f35135c5c4623dda5c298a1b0da07d2f97d9ebca65b7d23acb0ffcedf8ed4098",
}
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as file:
        while chunk := file.read(1 << 20):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)

    with zipfile.ZipFile(sys.argv[1]) as archive:
        for name in SHA256:
            archive.extract(name, DATA_DIR)

    for name, expected in SHA256.items():
        if sha256(DATA_DIR / name) != expected:
            raise SystemExit(f"Checksum mismatch: {name}")
        print(f"OK  {name}")
    print(f"Dataset ready in {DATA_DIR}")


if __name__ == "__main__":
    main()
