"""Package original Skill roots as one portable Agent Plugins archive; no installs."""
import argparse
import io
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
import zipfile

import yaml

SCHEMAS = "https://agent-plugins.org/schemas/1.0.0/"
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
RESOURCE_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml"}
MAX_FILE = 1024 * 1024
MAX_BUNDLE = 20 * MAX_FILE


def beneath(file: Path, root: Path) -> bytes:
    file.resolve().relative_to(root)
    if file.is_symlink() or not file.is_file():
        raise ValueError(f"Expected a regular file: {file}")
    with file.open("rb") as stream:
        data = stream.read(MAX_FILE + 1)
    if len(data) > MAX_FILE:
        raise ValueError(f"Resource exceeds 1 MiB: {file}")
    return data


def package(source: Path, version: str, mcp_url: str | None = None, selected: str | None = None) -> bytes:
    if VERSION.fullmatch(version) is None:
        raise ValueError("Version must be three nonnegative SemVer components")
    source = source.resolve(strict=True)
    skill_root = source / "skills"
    if not skill_root.is_dir() or skill_root.is_symlink():
        raise ValueError("Source must contain a regular skills directory")
    manifest = json.loads(beneath(source / "plugin.json", source))
    if manifest.get("name") != "openworkflows" or manifest.get("$schema") != SCHEMAS + "plugin.schema.json":
        raise ValueError("unexpected portable manifest identity")
    manifest["version"] = version
    name = manifest["name"]
    if selected:
        manifest["name"] = name = f"openworkflows-{selected}"
        manifest["extensions"]["com.openai"]["interface"]["displayName"] = f"OpenWorkflows · {selected.title()}"
    files: dict[str, bytes] = {}
    enc = lambda payload: (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode()
    files["plugin.json"] = enc(manifest)
    if mcp_url:
        u = urlsplit(mcp_url)
        if (u.scheme != "https" or not u.hostname or not u.path.endswith("/mcp")
            or u.username or u.password or u.query or u.fragment or any(c.isspace() for c in mcp_url)):
            raise ValueError("Pass a verified credential-free HTTPS /mcp endpoint")
        files["mcp.json"] = enc({"$schema": SCHEMAS + "mcp.schema.json", "mcpServers": {
            "openworkflows": {"type": "streamable-http", "url": mcp_url,
                              "extensions": {"com.openai": {"auth": {"type": "none"}}}}
        }})
    if selected and (NAME.fullmatch(selected) is None or not (skill_root / selected).is_dir()):
        raise ValueError("unknown or invalid skill selector")
    for directory in sorted(skill_root.iterdir()):
        if directory.is_symlink():
            raise ValueError(f"No symlink skill directories: {directory.name}")
        if not directory.is_dir() or directory.name.startswith("."):
            continue
        slug = directory.name
        if selected and slug != selected:
            continue
        if NAME.fullmatch(slug) is None or len(slug) > 64:
            raise ValueError(f"Invalid skill name: {slug}")
        top = directory / "SKILL.md"
        if not top.is_file():
            raise ValueError(f"Missing native skill entrypoint: {slug}")
        entry = beneath(top, source)
        parts = entry.decode("utf-8").splitlines()
        if not parts or parts[0] != "---" or "---" not in parts[1:]:
            raise ValueError(f"Missing YAML frontmatter: {slug}")
        end = parts.index("---", 1)
        metadata = yaml.safe_load("\n".join(parts[1:end]))
        if (not isinstance(metadata, dict) or metadata.get("name") != slug
            or not isinstance(metadata.get("description"), str) or not metadata["description"].strip()
            or not any(line.strip() for line in parts[end+1:])):
            raise ValueError(f"Invalid name, description, or body: {slug}")
        files[f"skills/{slug}/SKILL.md"] = entry
        for resource_dir in ("references", "agents", "assets"):
            base = directory / resource_dir
            if base.is_symlink():
                raise ValueError(f"No symlink resource directories: {base}")
            if not base.is_dir():
                continue
            for file in sorted(base.rglob("*")):
                if file.is_symlink():
                    raise ValueError(f"No symlink resources: {file}")
                relative = file.relative_to(directory)
                if file.is_dir() or any(piece.startswith(".") for piece in relative.parts):
                    continue
                if file.suffix.lower() not in RESOURCE_SUFFIXES:
                    raise ValueError(f"Only text skill resources are supported: {file}")
                data = beneath(file, source)
                data.decode("utf-8")
                files[f"skills/{slug}/{relative.as_posix()}"] = data
    if not any(path.endswith("/SKILL.md") for path in files):
        raise ValueError("Expected at least one original Skill")
    for path in ("LICENSE", "NOTICE", "THIRD_PARTY_NOTICES.md"):
        if (source / path).exists():
            files[path] = beneath(source / path, source)
    if sum(map(len, files.values())) > MAX_BUNDLE:
        raise ValueError("Package exceeds the 20 MiB local safety limit")
    result = io.BytesIO()
    with zipfile.ZipFile(result, "w") as archive:
        for path, data in sorted(files.items()):
            info = zipfile.ZipInfo(f"{name}/{path}", (1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    return result.getvalue()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--version", required=True, help="Plugin version, e.g. 0.3.0")
    parser.add_argument("--skill", help="Package only one native Skill from the same source")
    parser.add_argument("--public-mcp-url", help="Optional verified anonymous HTTPS /mcp endpoint; never inferred")
    args = parser.parse_args()
    try:
        if args.out.resolve().is_relative_to(args.source.resolve()):
            raise ValueError("Place the archive outside the source directory")
        if args.out.suffix != ".zip":
            raise ValueError("Output must be a .zip file")
        data = package(args.source, args.version, args.public_mcp_url, args.skill)
        with args.out.open("xb") as out:
            out.write(data)
        print(args.out)
    except (OSError, ValueError, yaml.YAMLError) as error:
        parser.exit(1, f"Packaging failed: {error}\n")


if __name__ == "__main__":
    main()

