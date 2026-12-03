"""Entry point: `uv run python -m project.main`.

With API keys: `with-keys uv run python -m project.main`.
"""

import os
from pathlib import Path

import yaml

from project.core import add


def load_config(path: str = "configs/default.yaml") -> dict:
    return yaml.safe_load(Path(path).read_text())


def main() -> None:
    cfg = load_config()
    print(f"config: {cfg}")
    print(f"add(2, 3) = {add(2, 3)}")
    # Keys arrive as env variables (via with-keys). Show only WHETHER they exist, never values.
    needed = [
        line.split("=")[0]
        for line in Path(".env.example").read_text().splitlines()
        if line and not line.startswith("#")
    ]
    for name in needed:
        print(f"{name}: {'set' if os.environ.get(name) else 'missing'}")


if __name__ == "__main__":
    main()
