"""DOC-1 to DOC-3 in SPEC.md: the docs stay usable as the source of truth and easy to
navigate. Requirement IDs are unique and each names its tests, every test module the docs cite
exists, every relative link (and #section) resolves, every mention of a repo doc, test module
or source file is a link, and no link is trapped inside code formatting."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "SPEC.md"
ARCHITECTURE = ROOT / "docs" / "ARCHITECTURE.md"
DOCS = [SPEC, ARCHITECTURE, ROOT / "docs" / "GUIDE.md"] + [
    ROOT / name for name in ("README.md", "CLAUDE.md", "AGENTS.md", "DESIGN.md", "CHANGELOG.md")]
# A requirement is defined in bold: **EX-1** or **SEC-1 Short title.**
REQUIREMENT = re.compile(r"\*\*([A-Z]+-\d+)\b")
# A requirement's definition: its bullet line plus indented continuation lines.
REQUIREMENT_BLOCK = re.compile(r"^- \*\*([A-Z]+-\d+)\b.*(?:\n[ \t]+\S.*)*", re.MULTILINE)
# Its own "Verified by:" line, at the start of a continuation line, so a requirement whose
# text merely quotes the phrase (as DOC-1 does) doesn't count as verified.
VERIFIED_LINE = re.compile(r"^[ \t]+Verified by:", re.MULTILINE)
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
CODE_SPAN = re.compile(r"(`+)(.+?)\1")
FENCE = re.compile(r"^\s*(```|~~~)")
# Things that must be links when mentioned: this repo's docs, test modules and source files.
MENTION = re.compile(r"(?<![\w/.-])((?:docs/)?(?:SPEC|README|CHANGELOG|CLAUDE|AGENTS|DESIGN|"
                     r"ARCHITECTURE|GUIDE)\.md|test_\w+|src/[\w./-]*\w)(?![\w/-])")


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def prose_lines(path: Path):
    """(line number, line) outside code blocks; headings excluded (they become anchors)."""
    fenced = False
    for n, line in enumerate(text(path).splitlines(), 1):
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced and not re.match(r"^\s*#{1,6}\s", line):
            yield n, line


def anchor(heading: str) -> str:
    """The #id GitHub and VS Code give a heading: lowercase, punctuation dropped (except - and
    _), spaces to hyphens."""
    plain = re.sub(r"`|\*|\[([^\]]*)\]\([^)]*\)", r"\1", heading).strip().lower()
    return re.sub(r"[^\w\- ]", "", plain).replace(" ", "-")


def anchors(path: Path) -> set[str]:
    fenced, found = False, set()
    for line in text(path).splitlines():
        if FENCE.match(line):
            fenced = not fenced
        m = None if fenced else re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if m:
            found.add(anchor(m.group(1)))
    return found


def is_cited(ref: str) -> bool:
    """Only names that exist in this repo must be linked (`test_stub` in prose isn't a module)."""
    if ref.startswith("test_"):
        return (ROOT / "tests" / f"{ref}.py").is_file()
    if ref.startswith("src/"):
        return (ROOT / ref).exists()
    return True


class SpecDocsTests(unittest.TestCase):
    def test_requirement_ids_are_defined_once(self):
        ids = REQUIREMENT.findall(text(SPEC))
        self.assertTrue(ids)
        self.assertEqual(sorted(i for i in set(ids) if ids.count(i) > 1), [])

    def test_every_requirement_names_how_it_is_verified(self):
        blocks = REQUIREMENT_BLOCK.finditer(text(SPEC))
        untraced = [m.group(1) for m in blocks if not VERIFIED_LINE.search(m.group(0))]
        self.assertEqual(untraced, [], "requirements without a 'Verified by:' line")

    def test_ids_cited_in_architecture_exist_in_the_spec(self):
        defined = set(REQUIREMENT.findall(text(SPEC)))
        cited = set(re.findall(r"`([A-Z]+-\d+)`", text(ARCHITECTURE)))
        self.assertTrue(cited)
        self.assertEqual(cited - defined, set())

    def test_cited_test_modules_exist(self):
        for doc in (SPEC, ARCHITECTURE):
            for module in set(re.findall(r"`(test_\w+)`", text(doc))):
                with self.subTest(doc=doc.name, module=module):
                    self.assertTrue((ROOT / "tests" / f"{module}.py").is_file())

    def test_relative_links_and_sections_resolve(self):
        for doc in DOCS:
            for n, line in prose_lines(doc):
                for target in LINK.findall(line):
                    if re.match(r"^[a-z]+:", target):  # http:, mailto:
                        continue
                    path, _, section = target.partition("#")
                    dest = (doc.parent / path).resolve() if path else doc
                    with self.subTest(doc=doc.name, line=n, target=target):
                        self.assertTrue(dest.exists(), "no such file")
                        if section and dest.suffix == ".md":
                            self.assertIn(section, anchors(dest), "no such section")

    def test_every_mention_of_a_repo_file_is_a_link(self):
        for doc in DOCS:
            for n, line in prose_lines(doc):
                prose = LINK.sub("", line)
                for ref in MENTION.findall(prose):
                    if ref in (doc.name, doc.relative_to(ROOT).as_posix()) or not is_cited(ref):
                        continue
                    with self.subTest(doc=doc.name, line=n, mention=ref):
                        self.fail(f"{doc.name}:{n} mentions {ref} without linking it")

    def test_no_link_is_trapped_inside_code_formatting(self):
        # `[`x`](y)` and `[x](y)` both render as literal text, not a link.
        for doc in DOCS:
            for n, line in prose_lines(doc):
                spans = [m.group(2) for m in CODE_SPAN.finditer(line)]
                with self.subTest(doc=doc.name, line=n):
                    self.assertNotRegex(line, r"`\[`")
                    self.assertEqual([s for s in spans if LINK.search(s)], [])


if __name__ == "__main__":
    unittest.main()
