"""Use the same character treatment and export names in both stages of 001."""
import os

look = os.environ.get("CHARACTER_LOOK", "paper")
variant = {"paper": "", "clean": "-utan-figurtextur", "polished": "-polerad"}[look]
character_texture = look == "paper"
polish = look == "polished"
