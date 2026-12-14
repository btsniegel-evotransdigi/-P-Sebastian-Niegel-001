"""Konsistenztests für die Versionierung des IP-Patches.

Prüft, dass `scope.version` im Patch, die Datei `VERSION` und der neueste
Eintrag in `CHANGELOG.md` zusammenpassen und dass der `versioning`-Block
vollständig und korrekt verdrahtet ist. Keine Abhängigkeiten außer der
Python-Standardbibliothek.

Ausführen:  python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import ast
import re
import unittest
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
README = REPO_ROOT / "README.md"
VERSION_FILE = REPO_ROOT / "VERSION"
CHANGELOG = REPO_ROOT / "CHANGELOG.md"

SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
CHANGELOG_ENTRY = re.compile(r"^## \[(\d+\.\d+\.\d+)\] - (\d{4}-\d{2}-\d{2})$", re.MULTILINE)


def load_patch() -> dict:
    """Liest das `ip_patch = { ... }`-Literal aus README.md."""
    text = README.read_text(encoding="utf-8")
    marker = "ip_patch = "
    if marker not in text:
        raise AssertionError("README.md enthält keine Zuweisung 'ip_patch = '")
    return ast.literal_eval(text.split(marker, 1)[1])


def semver_tuple(version: str) -> tuple[int, int, int]:
    match = SEMVER.match(version)
    if not match:
        raise AssertionError(f"'{version}' ist keine gültige SemVer-Version")
    return tuple(int(part) for part in match.groups())


def changelog_entries() -> list[dict]:
    """Alle Versionsabschnitte des Changelogs, neueste zuerst."""
    text = CHANGELOG.read_text(encoding="utf-8")
    matches = list(CHANGELOG_ENTRY.finditer(text))
    entries = []
    for index, match in enumerate(matches):
        body_end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        entries.append(
            {
                "version": match.group(1),
                "date": match.group(2),
                "body": text[match.end():body_end].strip(),
            }
        )
    return entries


class VersioningTest(unittest.TestCase):
    def setUp(self) -> None:
        self.patch = load_patch()
        self.scope = self.patch["scope"]
        self.versioning = self.patch["versioning"]
        self.entries = changelog_entries()

    def test_version_file_is_single_semver_line(self) -> None:
        raw = VERSION_FILE.read_text(encoding="utf-8")
        lines = [line for line in raw.splitlines() if line.strip()]
        self.assertEqual(len(lines), 1, "VERSION darf nur eine Versionszeile enthalten")
        self.assertRegex(lines[0].strip(), SEMVER)

    def test_version_file_matches_scope_version(self) -> None:
        version_in_file = VERSION_FILE.read_text(encoding="utf-8").strip()
        self.assertEqual(
            version_in_file,
            self.scope["version"],
            "VERSION und scope.version müssen identisch sein",
        )

    def test_versioning_block_is_complete(self) -> None:
        self.assertEqual(self.versioning.get("scheme"), "SemVer")
        self.assertEqual(set(self.versioning["bump_rules"]), {"major", "minor", "patch"})
        for level, rule in self.versioning["bump_rules"].items():
            self.assertTrue(rule.strip(), f"bump_rules.{level} darf nicht leer sein")
        self.assertEqual(
            len(set(self.versioning["bump_rules"].values())),
            3,
            "Die drei bump_rules müssen sich unterscheiden",
        )

    def test_versioning_referenced_files_exist(self) -> None:
        for key in ("version_file", "changelog"):
            referenced = Path(self.versioning[key])
            self.assertFalse(referenced.is_absolute(), f"{key} muss ein relativer Pfad sein")
            self.assertTrue(
                (REPO_ROOT / referenced).is_file(),
                f"versioning.{key} verweist auf fehlende Datei {referenced}",
            )

    def test_changelog_has_entries(self) -> None:
        self.assertGreaterEqual(len(self.entries), 1, "CHANGELOG.md braucht mindestens einen Eintrag")

    def test_changelog_versions_are_valid_and_unique(self) -> None:
        versions = [entry["version"] for entry in self.entries]
        for version in versions:
            self.assertRegex(version, SEMVER)
        self.assertEqual(len(versions), len(set(versions)), "Changelog-Versionen müssen eindeutig sein")

    def test_changelog_is_sorted_newest_first(self) -> None:
        versions = [semver_tuple(entry["version"]) for entry in self.entries]
        self.assertEqual(
            versions,
            sorted(versions, reverse=True),
            "Changelog-Einträge müssen absteigend sortiert sein",
        )

    def test_changelog_latest_matches_current_version(self) -> None:
        latest = self.entries[0]["version"]
        self.assertEqual(
            latest,
            self.scope["version"],
            "Der neueste Changelog-Eintrag muss scope.version entsprechen",
        )
        self.assertEqual(latest, VERSION_FILE.read_text(encoding="utf-8").strip())

    def test_changelog_dates_are_valid_and_not_increasing(self) -> None:
        parsed = []
        for entry in self.entries:
            try:
                parsed.append(date.fromisoformat(entry["date"]))
            except ValueError:
                self.fail(f"Ungültiges Datum im Changelog: {entry['date']}")
        self.assertEqual(parsed, sorted(parsed, reverse=True), "Changelog-Daten müssen absteigend sein")

    def test_latest_changelog_date_matches_updated_at(self) -> None:
        latest_date = self.entries[0]["date"]
        self.assertEqual(
            latest_date,
            self.scope["updated_at"][:10],
            "Das Datum des neuesten Eintrags muss scope.updated_at entsprechen",
        )

    def test_scope_timestamps_are_consistent(self) -> None:
        created = self.scope["created_at"][:10]
        updated = self.scope["updated_at"][:10]
        date.fromisoformat(created)
        date.fromisoformat(updated)
        self.assertLessEqual(created, updated, "scope.updated_at darf nicht vor created_at liegen")

    def test_changelog_entries_have_content(self) -> None:
        for entry in self.entries:
            self.assertTrue(entry["body"], f"Eintrag {entry['version']} hat keinen Inhalt")
            self.assertIn(
                "###",
                entry["body"],
                f"Eintrag {entry['version']} braucht mindestens eine Untergruppe (### ...)",
            )


if __name__ == "__main__":
    unittest.main()
