import argparse
from pathlib import Path


def generate_dataset(root):
    root.mkdir()

    photos = root / "photos"
    for year in range(2015, 2025):
        for month in range(1, 13):
            album = photos / str(year) / f"{month:02d}"
            album.mkdir(parents=True)
            for number in range(20 + (year * month) % 180):
                (album / f"photo-{number:04d}.jpg").touch()

    projects = root / "projects"
    for number in range(40):
        project = projects / f"project-{number:02d}"
        source = project / "src"
        source.mkdir(parents=True)
        (project / ".ignore").write_bytes(b"build/\n")
        for module in range(2 + number % 12):
            package = source / f"module{module:02d}"
            package.mkdir()
            (package / "main.py").write_bytes(b"pass\n")
            (package / "notes.txt").write_bytes(b"Benchmark input\n")
        if number % 4 == 0:
            build = project / "build" / "objects"
            build.mkdir(parents=True)
            for artifact in range(50):
                (build / f"module-{artifact:02d}.o").touch()

    (root / "latest-photos").symlink_to("photos/2024", target_is_directory=True)
    (root / "project-notes.txt").symlink_to(
        "projects/project-00/src/module00/notes.txt"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a benchmark directory tree.")
    parser.add_argument("directory", type=Path, help="new directory to create")
    args = parser.parse_args()
    try:
        generate_dataset(args.directory)
    except FileExistsError as error:
        parser.exit(1, f"{error}\n")
