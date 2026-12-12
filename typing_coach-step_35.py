# === Stage 35: Ротация резервных копий ===
# Project: TypingCoach
from __future__ import annotations

import os
import shutil
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import List

MAX_BACKUPS = 5


@dataclass
class BackupConfig:
    directory: Path
    max_backups: int = MAX_BACKUPS

    def resolve_directory(self) -> Path:
        directory = self.directory
        if not directory.is_absolute():
            directory = Path.cwd() / directory
        directory = directory.expanduser()
        directory.mkdir(parents=True, exist_ok=True)
        return directory


def _sort_backups(directory: Path) -> List[Path]:
    backups = sorted(
        directory.glob("backup_*.tmp"),
        key=lambda file: file.stat().st_mtime,
        reverse=True,
    )
    return backups


def create_backup(source: Path, config: BackupConfig) -> Path:
    directory = config.resolve_directory()
    shutil.copy2(source, directory / "backup_latest.tmp")
    backups = _sort_backups(directory)
    for existing in backups[1:]:
        if existing.exists():
            existing.unlink()
    return directory / "backup_latest.tmp"


def rotate_backups(directory: Path, config: BackupConfig) -> List[Path]:
    backups = _sort_backups(directory)
    if len(backups) <= config.max_backups:
        return backups
    removed = []
    while len(backups) > config.max_backups:
        oldest = backups[-1]
        backups.pop()
        if oldest.exists():
            removed.append(oldest)
            oldest.unlink()
    return removed


def list_backups(directory: Path, config: BackupConfig) -> List[Path]:
    directory = config.resolve_directory()
    return _sort_backups(directory)


def restore_backup(backup: Path, destination: Path) -> None:
    shutil.copy2(backup, destination)


def remove_backup(backup: Path) -> None:
    if backup.exists():
        backup.unlink()


def backup_manager(config: BackupConfig) -> None:
    backups = list_backups(config.resolve_directory(), config)
    print(f"Found {len(backups)} backup(s) in {config.resolve_directory()}.")
    for index, backup in enumerate(backups, start=1):
        size = backup.stat().st_size
        print(f"  {index}. {backup.name} ({size} bytes)")


def main() -> None:
    start = time.perf_counter()
    source = Path("data.json")
    config = BackupConfig(directory="backups", max_backups=MAX_BACKUPS)
    target = create_backup(source, config)
    removed = rotate_backups(config.resolve_directory(), config)
    backup_manager(config)
    print(f"Backup created at {target}.")
    print(f"Removed {len(removed)} outdated backup(s).")
    print(f"Operation took {time.perf_counter() - start:.4f} seconds.")


if __name__ == "__main__":
    main()
