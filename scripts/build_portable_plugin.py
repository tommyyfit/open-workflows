"""Build the offline-only OpenWorkflows portable archive from reviewed resources."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import zipfile

import yaml

SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
RESOURCE = re.compile(r"(?:plugin\.json|LICENSE|THIRD_PARTY_NOTICES\.md|upstream-licenses/license-(?:kwp|banking|law|office)\.txt|skills/[a-z0-9-]+/(?:SKILL\.md|references/[a-zA-Z0-9-]+\.md))")
MAX_FILE = 1024 * 1024
MAX_BUNDLE = 20 * MAX_FILE
MAX_ENTRIES = 100
ALL_SKILLS = set("sales marketing finance legal hr support operations product data design engineering small-business banking law office citation-audit commitment-ledger dataset-reconciliation project-handoff revision-diff research-visuals motion-graphics".split())


def safe_read(file: Path, root: Path) -> bytes:
    file.resolve().relative_to(root)
    if file.is_symlink() or not file.is_file():
        raise ValueError(f"Expected a regular file: {file.name}")
    with file.open("rb") as stream:
        contents = stream.read(MAX_FILE + 1)
    if len(contents) > MAX_FILE:
        raise ValueError(f"Resource exceeds 1 MiB: {file.name}")
    return contents


def checked_resources(root: Path) -> dict[str, bytes]:
    lock = json.loads(safe_read(root / "distribution.json", root))
    names = lock.get("sha256") if type(lock) is dict else None
    if type(names) is not dict or type(lock.get("version")) is not int or lock["version"] != 1 or not 1 <= len(names) <= MAX_ENTRIES:
        raise ValueError("Invalid reviewed resource lock")
    if len({s.casefold() for s in names}) != len(names):
        raise ValueError("Case-insensitive resource collision")
    if any(not RESOURCE.fullmatch(s) or not isinstance(d, str) or not re.fullmatch(r"[a-f0-9]{64}", d) for s, d in names.items()):
        raise ValueError("Unexpected resource path or digest")
    observed = set()
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError("Symlinks are not allowed in the distribution tree")
        if path.is_file():
            observed.add(path.relative_to(root).as_posix())
            if len(observed) > MAX_ENTRIES + 1:
                raise ValueError("Too many distribution source files")
    if observed != set(names) | {"distribution.json"}:
        raise ValueError("Distribution source differs from the reviewed file list")
    files, total = {}, 0
    for name, digest in names.items():
        data = safe_read(root / name, root)
        total += len(data)
        if total > MAX_BUNDLE:
            raise ValueError("Package exceeds the 20 MiB local safety limit")
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"Resource digest changed: {name}")
        data.decode("utf-8")
        files[name] = data
    return files


def skill_metadata(data: bytes, slug: str) -> dict:
    parts = data.decode("utf-8").splitlines()
    if not parts or parts[0] != "---" or "---" not in parts[1:]:
        raise ValueError(f"Missing YAML frontmatter: {slug}")
    end = parts.index("---", 1)
    metadata = yaml.safe_load("\n".join(parts[1:end]))
    if (type(metadata) is not dict or metadata.get("name") != slug
            or type(metadata.get("description")) is not str
            or not 1 <= len(metadata["description"].strip()) <= 1024
            or not any(line.strip() for line in parts[end + 1:])):
        raise ValueError(f"Invalid name, description, or body: {slug}")
    return metadata


def package(source: Path, version: str, selected: str | None = None) -> bytes:
    if VERSION.fullmatch(version) is None:
        raise ValueError("Version must be three nonnegative SemVer components")
    if selected and selected not in ALL_SKILLS:
        raise ValueError("Unknown skill selector")
    if source.is_symlink():
        raise ValueError("Source cannot be a symbolic link")
    files = checked_resources(source.resolve(strict=True))
    manifests = {PurePosixPath(p).parts[1]: v for p, v in files.items() if p.endswith("/SKILL.md")}
    if set(manifests) != ALL_SKILLS or not {"plugin.json", "LICENSE", "THIRD_PARTY_NOTICES.md"} <= set(files):
        raise ValueError("Missing canonical suite resources")
    all_meta = {slug: skill_metadata(data, slug) for slug, data in manifests.items()}
    manifest = json.loads(files["plugin.json"])
    if manifest.get("name") != "openworkflows" or manifest.get("$schema") != SCHEMA or "mcpServers" in manifest:
        raise ValueError("Unexpected portable manifest identity or configuration")
    manifest["version"] = version
    name = "openworkflows"
    if selected:
        manifest["name"] = name = f"openworkflows-{selected}"
        label = selected.replace("-", " ").title()
        desc = all_meta[selected]["description"]
        ui = manifest["extensions"]["com.openai"]["interface"]
        manifest["description"] = desc
        ui.update(displayName=f"OpenWorkflows · {label}", shortDescription=f"{label} workflow",
                  longDescription=desc, defaultPrompt=f"Use the {label} Skill for this task.")
        files = {path: data for path, data in files.items()
                 if not path.startswith("skills/") or path.startswith(f"skills/{selected}/")}
    files["plugin.json"] = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
    archive_bytes = io.BytesIO()
    with zipfile.ZipFile(archive_bytes, "w") as archive:
        for path, data in sorted(files.items()):
            info = zipfile.ZipInfo(f"{name}/{path}", (1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    return archive_bytes.getvalue()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--skill", help="Package one native Skill from the reviewed suite")
    args = parser.parse_args()
    try:
        if args.out.resolve().is_relative_to(args.source.resolve()) or args.out.suffix != ".zip":
            raise ValueError("Place the .zip archive outside the source directory")
        data = package(args.source, args.version, args.skill)
        with args.out.open("xb") as out:
            out.write(data)
        print(args.out)
    except (OSError, ValueError, yaml.YAMLError) as error:
        parser.exit(1, f"Packaging failed: {error}\n")


if __name__ == "__main__":
    main()
