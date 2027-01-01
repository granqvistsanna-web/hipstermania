"""Gemensam figurstil för förhandsvisning och export av Hipstermania."""
import json
import os
import sys
from pathlib import Path

settings = json.loads(Path(__file__).with_name("character-look.json").read_text(encoding="utf-8"))
look = os.environ.get("CHARACTER_LOOK") or settings["default"]
if __name__ == "__main__" and sys.argv[1:]:
    flags = {"--polish": "polished", "--no-character-texture": "clean", "--paper": "paper"}
    if len(sys.argv) != 2 or sys.argv[1] not in flags:
        sys.exit("Välj --polish, --no-character-texture eller --paper.")
    look = flags[sys.argv[1]]

if look not in settings["suffix"]:
    sys.exit(f"Okänd figurstil {look!r}")
variant = settings["suffix"][look]
character_texture = look == "paper"
polish = look == "polished"

if __name__ == "__main__":
    print(look)
