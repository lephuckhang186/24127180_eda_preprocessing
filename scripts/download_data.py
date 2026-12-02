"""Download the two selected raw datasets without preprocessing them."""

import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
MAX_FILE_BYTES = 10 * 1024 * 1024
ADULT_REVISION = "92a7e798c55daf34bcf1ff4863e480616dea38c6"
BANKING_REVISION = "57ec275d8078af65b7731c2a98be812d844a6d6b"
SOURCES = [
    (
        "data/raw/adult/adult.csv",
        "https://huggingface.co/datasets/scikit-learn/adult-census-income/"
        f"resolve/{ADULT_REVISION}/adult.csv",
    ),
    *[
        (
            f"data/raw/banking77/{name}",
            "https://raw.githubusercontent.com/PolyAI-LDN/task-specific-datasets/"
            f"{BANKING_REVISION}/banking_data/{name}",
        )
        for name in ("train.csv", "test.csv", "categories.json")
    ],
]


def main() -> None:
    manifest_path = ROOT / "data" / "sources.json"
    known_files = {}
    if manifest_path.exists():
        previous = json.loads(manifest_path.read_text(encoding="utf-8"))
        known_files = {item["path"]: item for item in previous["files"]}

    files = []
    for relative_path, url in SOURCES:
        destination = ROOT / relative_path
        known = known_files.get(relative_path)
        if destination.exists() and known and known["url"] == url:
            payload = destination.read_bytes()
            if (
                len(payload) != known["bytes"]
                or hashlib.sha256(payload).hexdigest() != known["sha256"]
            ):
                raise FileExistsError(
                    f"Existing file differs from the manifest; preserved: {relative_path}"
                )
            action = "Verified existing"
        else:
            request = Request(url, headers={"User-Agent": "Lab1-data-preparation"})
            with urlopen(request, timeout=60) as response:
                payload = response.read(MAX_FILE_BYTES + 1)
            if not payload or len(payload) > MAX_FILE_BYTES:
                raise ValueError(f"Empty file or download exceeds 10 MiB: {url}")
            if destination.exists() and destination.read_bytes() != payload:
                raise FileExistsError(
                    f"Existing file differs from the source; preserved: {relative_path}"
                )
            if destination.exists():
                action = "Verified existing"
            else:
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(payload)
                action = "Downloaded"

        files.append(
            {
                "path": relative_path,
                "url": url,
                "bytes": len(payload),
                "sha256": hashlib.sha256(payload).hexdigest(),
            }
        )
        print(f"{action}: {relative_path} ({len(payload):,} bytes)")

    manifest = {
        "adult_revision": ADULT_REVISION,
        "banking77_revision": BANKING_REVISION,
        "files": files,
    }
    serialized = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    if (
        not manifest_path.exists()
        or manifest_path.read_text(encoding="utf-8").replace("\r\n", "\n") != serialized
    ):
        manifest_path.write_text(serialized, encoding="utf-8")
    print(f"Total: {sum(file['bytes'] for file in files):,} bytes. Raw data unchanged.")


if __name__ == "__main__":
    main()
