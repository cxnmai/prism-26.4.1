"""Build the Prism-importable Modrinth pack from this checkout."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parent
game = root / "minecraft"
output = root / "prism-26.4.1.mrpack"

settings = [game / "options.txt", game / "debug-profile.json"]
for folder in ("config", "data"):
    settings.extend(path for path in (game / folder).rglob("*") if path.is_file())
settings.append(game / "resourcepacks" / "ModMenuHelper.zip")

with ZipFile(output, "w", ZIP_DEFLATED) as pack:
    pack.write(root / "modrinth.index.json", "modrinth.index.json")
    pack.write(root / "licenses" / "ModMenuHelper.txt", "licenses/ModMenuHelper.txt")
    for path in sorted(settings):
        pack.write(path, f"overrides/{path.relative_to(game).as_posix()}")

print(output)
