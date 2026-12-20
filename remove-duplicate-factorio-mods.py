#!/usr/bin/python3

import glob
from pathlib import Path
from collections import defaultdict

# Automatically locate the Factorio mods directory
MOD_DIRECTORY = Path.home() / "AppData" / "Roaming" / "Factorio" / "mods"

# Set to False to actually delete old versions
DRY_RUN = False


def get_name_and_version(file):
    # Extract filename without its directory
    filename = file.stem

    # Split at the LAST underscore
    name, version = filename.rsplit("_", 1)

    return name, version


def compare_versions(v1, v2):
    return tuple(map(int, v1.split("."))) > tuple(map(int, v2.split(".")))


def main():
    print(f"Scanning: {MOD_DIRECTORY}")

    if not MOD_DIRECTORY.is_dir():
        print("ERROR: Factorio mods directory not found!")
        return

    mod_files = [
        Path(f) for f in glob.glob(str(MOD_DIRECTORY / "*.zip"))
    ]

    print(f"Found {len(mod_files)} ZIP files.")

    mods = defaultdict(list)

    for file in mod_files:
        try:
            name, version = get_name_and_version(file)
            mods[name].append((version, file))
        except (ValueError, IndexError):
            print(f"Skipping unrecognized filename: {file.name}")

    for name, versions in mods.items():

        if len(versions) <= 1:
            continue

        # Sort versions from oldest to newest
        versions.sort(key=lambda item: tuple(
            map(int, item[0].split("."))
        ))

        highest_version, highest_file = versions[-1]

        print(f"\nDuplicate mod found: {name}")
        print(f"Keeping version: {highest_version}")

        for version, file in versions[:-1]:
            print(f"Removing old version: {version}")

            if DRY_RUN:
                print(f"[DRY RUN] Would delete: {file}")
            else:
                file.unlink()
                print(f"Deleted: {file}")

    print("\nFinished scanning mods.")


if __name__ == "__main__":
    main()
