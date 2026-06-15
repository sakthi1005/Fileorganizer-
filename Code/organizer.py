import os
import shutil
import logging
import argparse
from pathlib import Path

CATEGORY_MAP = {
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".bmp": "Images",
    ".svg": "Images",

    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".pptx": "Documents",

    ".mp4": "Videos",
    ".avi": "Videos",
    ".mov": "Videos",
    ".mkv": "Videos",

    ".mp3": "Audio",
    ".wav": "Audio",
    ".flac": "Audio",

    ".py": "Code",
    ".js": "Code",
    ".html": "Code",
    ".css": "Code",
    ".java": "Code",
    ".cpp": "Code",
    ".c": "Code",
    ".json": "Code",

    ".zip": "Archives",
    ".rar": "Archives",
    ".7z": "Archives",
    ".tar": "Archives",
}


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler("organizer.log"),
            logging.StreamHandler()
        ]
    )


def organize_files(source_folder, dry_run=False):
    moved = 0
    skipped = 0
    errors = 0

    source_folder = Path(source_folder)

    if not source_folder.exists():
        logging.error(f"Source folder does not exist: {source_folder}")
        return

    logging.info(f"Scanning folder: {source_folder}")

    for entry in os.scandir(source_folder):

        if not entry.is_file():
            continue

        file_path = Path(entry.path)
        extension = file_path.suffix.lower()

        category = CATEGORY_MAP.get(extension)

        if category is None:
            skipped += 1
            logging.info(
                f"Skipped '{file_path.name}' (unknown extension)"
            )
            continue

        destination_folder = source_folder / category
        destination_file = destination_folder / file_path.name

        try:
            if dry_run:
                logging.info(
                    f"[DRY RUN] Would move "
                    f"'{file_path.name}' -> '{category}/'"
                )
            else:
                os.makedirs(destination_folder, exist_ok=True)

                shutil.move(
                    str(file_path),
                    str(destination_file)
                )

                logging.info(
                    f"Moved '{file_path.name}' -> '{category}/'"
                )

            moved += 1

        except PermissionError:
            errors += 1
            logging.error(
                f"Permission denied: {file_path}"
            )

        except FileNotFoundError:
            errors += 1
            logging.error(
                f"File not found: {file_path}"
            )

        except Exception as e:
            errors += 1
            logging.error(
                f"Unexpected error: {e}"
            )

    logging.info("-" * 50)
    logging.info("SUMMARY")
    logging.info(f"Files moved: {moved}")
    logging.info(f"Files skipped: {skipped}")
    logging.info(f"Errors: {errors}")
    logging.info("-" * 50)


def main():
    parser = argparse.ArgumentParser(
        description="Bulk File Organizer"
    )

    parser.add_argument(
        "--source",
        default=".",
        help="Source folder path (default: current folder)"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview actions without moving files"
    )

    args = parser.parse_args()

    setup_logging()

    organize_files(
        source_folder=args.source,
        dry_run=args.dry_run
    )


if __name__ == "__main__":
    main()