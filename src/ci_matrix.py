from __future__ import annotations

from configparser import ConfigParser
from pathlib import Path
from typing import Iterable, List, Set

import yaml

# Single source of truth for supported Python versions in this project.
SUPPORTED_PYTHONS: List[str] = ["3.8", "3.9", "3.10"]


def _normalise_version_string(version: str) -> str:
    """Normalise versions like "3.9-dev" to "3.9".

    This keeps the tests focused on the major.minor versions that we support,
    while still allowing CI config to use "-dev" suffixes when needed.
    """
    if version.endswith("-dev"):
        return version[:-4]
    return version


def read_github_actions_versions(path: str | Path = ".github/workflows/tests.yml") -> List[str]:
    """Read the Python versions from the GitHub Actions matrix.

    The function returns normalised versions such as "3.9" instead of
    "3.9-dev".
    """
    workflow_path = Path(path)
    if not workflow_path.exists():
        raise FileNotFoundError(workflow_path)

    data = yaml.safe_load(workflow_path.read_text(encoding="utf8")) or {}

    try:
        matrix = data["jobs"]["tests"]["strategy"]["matrix"]
        versions: Iterable[str] = matrix["python-version"]
    except Exception as exc:  # pragma: no cover - defensive programming
        raise KeyError("Could not find python-version matrix in workflow") from exc

    return [_normalise_version_string(v) for v in versions]


def _env_suffix_to_version(suffix: str) -> str:
    """Convert numeric tox suffixes like "38", "39", "310" to version strings.

    This small helper assumes all environments are Python 3.x and turns,
    for example, "39" into "3.9" and "310" into "3.10".
    """

    digits = suffix.strip()
    if not digits.isdigit():  # pragma: no cover - defensive guard
        raise ValueError(f"Invalid env suffix: {suffix!r}")
    if len(digits) == 1:
        # Unlikely in this project, but keep behaviour defined.
        return f"3.{digits}"
    return f"{digits[0]}.{digits[1:]}"


def _parse_tox_envlist(value: str) -> List[str]:
    """Convert a tox envlist to normalised Python versions.

    Examples::

        py{39,38}   -> ["3.9", "3.8"]
        py310       -> ["3.10"]
    """

    items: List[str] = []
    for raw in value.splitlines():
        raw = raw.strip()
        if not raw:
            continue
        if raw.startswith("py{") and raw.endswith("}"):
            inner = raw[3:-1]
            for part in inner.split(","):
                part = part.strip()
                if not part:
                    continue
                items.append(_env_suffix_to_version(part))
        elif raw.startswith("py") and raw[2:].isdigit():
            items.append(_env_suffix_to_version(raw[2:]))
    return items


def read_tox_versions(path: str | Path = "tox.ini") -> List[str]:
    """Read the Python versions implied by the tox envlist.

    The function only looks at environments that follow the naming scheme
    used in this small project (py38, py39, py{39,38}, etc.).
    """
    tox_path = Path(path)
    if not tox_path.exists():
        raise FileNotFoundError(tox_path)

    parser = ConfigParser()
    parser.read(tox_path)

    if not parser.has_section("tox") or not parser.has_option("tox", "envlist"):
        return []

    envlist_value = parser.get("tox", "envlist")
    return _parse_tox_envlist(envlist_value)


def current_ci_versions() -> Set[str]:
    """Return the set of Python versions covered by CI config.

    This aggregates versions from both GitHub Actions and tox.
    """
    gha = set(read_github_actions_versions())
    tox = set(read_tox_versions())
    return gha | tox
