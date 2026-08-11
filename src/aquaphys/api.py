from pathlib import Path
from typing import Protocol

class AquaPhys(Protocol):
    def render(self, clean_scene: dict, water_condition: dict, output_dir: Path) -> dict:
        """Return an UnderwaterSample-compatible mapping."""
        ...
