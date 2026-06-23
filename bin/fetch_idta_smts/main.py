#! /usr/bin/env python3

import subprocess
import tempfile
from pathlib import Path
import json
import yaml
import os
import shutil


def git_clone(url: str, dest: str, hash: str):
    subprocess.run(["git", "clone", "--depth", "1", url, dest], check=True)
    subprocess.run(
        ["git", "fetch", "--depth", "1", "origin", hash], cwd=dest, check=True
    )
    subprocess.run(["git", "checkout", hash], cwd=dest, check=True)


def main():
    script_dir = os.path.dirname(os.path.realpath(__file__))
    dst_root = Path(script_dir).parent.parent / "test/fixtures/idta_smts"
    print(f"Output directory: {dst_root}")
    shutil.rmtree(dst_root, ignore_errors=True)

    num_files = 0
    with tempfile.TemporaryDirectory() as tmpdir:
        git_clone(
            "https://github.com/admin-shell-io/submodel-templates",
            tmpdir,
            "37b53bfd7f8f997d05d64084eb32ec834927f59e",
        )
        src_root = Path(tmpdir) / "published"
        for path in src_root.rglob("*"):
            rel_path = path.relative_to(src_root)

            if path.is_file() and path.suffix == ".json":
                path.parent.mkdir(parents=True, exist_ok=True)
                yaml_path = (dst_root / rel_path).with_suffix(".yaml")
                yaml_path.parent.mkdir(parents=True, exist_ok=True)

                print(f"Converting {path}")
                print(f" -> {yaml_path}")

                with path.open() as f:
                    data = json.load(f)
                with yaml_path.open("w") as f:
                    yaml.safe_dump(data, f, sort_keys=True)
                num_files += 1

    print(f"Done. Converted {num_files} files.")

if __name__ == "__main__":
    main()
