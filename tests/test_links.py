import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def anchor(heading):
    """GitHub's anchor of a Markdown heading: lowercase, punctuation dropped, spaces to dashes."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


class LinksTest(unittest.TestCase):
    def test_links_to_readme_name_a_heading(self):
        readme = (ROOT / "README.md").read_text()
        anchors = {anchor(h) for h in re.findall(r"^#+\s+(.*)$", readme, re.M)}
        for doc in sorted((ROOT / "docs").glob("*.md")):
            for target in re.findall(r"\]\(\.\./README\.md#([^)]+)\)", doc.read_text()):
                if target not in anchors:
                    self.fail(f"docs/{doc.name} links to README.md#{target}, which no heading of README.md defines")


if __name__ == "__main__":
    unittest.main()
