import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
TOOLKIT = ROOT / "pr-review-toolkit"
FIXTURES = json.loads(
    (ROOT / ".github/prompts/test-data/pr-review-toolkit-scenarios.json").read_text(
        encoding="utf-8"
    )
)
VENDOR_TOOL = re.compile(
    r"\b(?:github|execute|deepcontext|desktop-commander|gh-actions|gh-issues)/"
    r"|\bmcp__\w+|\b(?:runSubagent|spawn_agent)\b"
    r"|`(?:Task|Agent|Read|Grep|Bash)`",
    re.IGNORECASE,
)


def read(path):
    return path.read_text(encoding="utf-8")


class TestPRReviewToolkit(unittest.TestCase):
    def check_portable_persona(self, markdown, aspect):
        self.assertTrue(markdown.startswith("---\n"))
        _, metadata, body = markdown.split("---\n", maxsplit=2)
        fields = [line.split(": ", maxsplit=1) for line in metadata.splitlines()]
        self.assertCountEqual(
            [key for key, _ in fields], ["name", "description", "aspect"]
        )
        self.assertEqual(dict(fields)["name"], aspect)
        self.assertEqual(dict(fields)["aspect"], aspect)
        self.assertTrue(dict(fields)["description"].strip())
        self.assertTrue(body.strip())
        self.assertNotRegex(markdown, VENDOR_TOOL)

    def test_personas_have_only_portable_frontmatter_and_vocabulary(self):
        personas = TOOLKIT / "personas"
        self.assertCountEqual(
            [path.stem for path in personas.glob("*.md")], FIXTURES["personas"]
        )
        for aspect in FIXTURES["personas"]:
            with self.subTest(aspect=aspect):
                self.check_portable_persona(read(personas / f"{aspect}.md"), aspect)

    def test_portability_check_rejects_vendor_specific_personas(self):
        for case in FIXTURES["forbidden_personas"]:
            with self.subTest(case=case):
                markdown = f"---\n{case['frontmatter']}\n---\n{case['body']}"
                with self.assertRaises(AssertionError):
                    self.check_portable_persona(markdown, "code")

    def test_every_adapter_points_to_the_canonical_driver(self):
        driver = TOOLKIT / "DRIVER.md"
        self.assertTrue(driver.is_file())
        for adapter in FIXTURES["adapters"]:
            with self.subTest(adapter=adapter):
                self.assertIn("pr-review-toolkit/DRIVER.md", read(ROOT / adapter))
        mapping = read(TOOLKIT / "TOOL-MAPPINGS.md")
        for surface in FIXTURES["surfaces"]:
            with self.subTest(surface=surface):
                self.assertIn(f"## {surface}\n", mapping)

    def test_legacy_entry_points_keep_their_workflow_and_name_replacement(self):
        for entry in FIXTURES["legacy_entries"]:
            with self.subTest(entry=entry["path"]):
                path = ROOT / entry["path"]
                content = read(path)
                if entry["frontmatter"]:
                    self.assertTrue(content.startswith("---\n"))
                    _, metadata, content = content.split("---\n", maxsplit=2)
                    self.assertEqual(
                        re.findall(r"^([\w-]+):", metadata, re.MULTILINE),
                        entry["frontmatter"],
                    )
                heading, notice, *body = content.strip().split("\n\n")
                self.assertEqual(heading, entry["heading"])
                replacement = re.fullmatch(
                    r"> Deprecated: use \[pr-review-toolkit\]\(([^)]+)\)\.", notice
                )
                self.assertIsNotNone(replacement)
                self.assertEqual(
                    (path.parent / replacement[1]).resolve(), TOOLKIT / "README.md"
                )
                self.assertTrue((path.parent / replacement[1]).is_file())
                self.assertIn(entry["workflow_marker"], "\n".join(body))

    def test_migration_docs_document_toolkit_without_replacing_human_review(self):
        for path in FIXTURES["migration_docs"]:
            with self.subTest(path=path):
                content = read(ROOT / path)
                self.assertIn("(pr-review-toolkit/README.md)", content)
                self.assertIn("(pr-review-toolkit/OUTPUT.md)", content)
                self.assertIn("OpenSpec", content)
                self.assertIn("acceptance criteria", content)
                self.assertIn("Human Review", content)
                self.assertNotRegex(content, r"(?<![\w-])review-pr(?![\w-])")
                for aspect in FIXTURES["personas"]:
                    self.assertIn(f"`{aspect}`", content)

    def test_driver_documents_exact_selection_rules(self):
        driver = read(TOOLKIT / "DRIVER.md")
        rows = re.findall(r"^\| `(\w+)` \| (.+) \|$", driver, re.MULTILINE)
        self.assertEqual(
            [{"aspect": aspect, "change": change} for aspect, change in rows],
            FIXTURES["selection"],
        )

    def test_documented_confidence_and_severity_contract(self):
        contract = read(TOOLKIT / "OUTPUT.md")
        minimum = int(re.search(r"Minimum confidence: (\d+)\.", contract)[1])
        self.assertEqual(
            [value for value in FIXTURES["confidence"] if value >= minimum],
            FIXTURES["expected_confidence"],
        )
        severity = re.search(r"^Severity bands: (.+)\.$", contract, re.MULTILINE)[1]
        self.assertEqual(re.findall(r"`(\w+)`", severity), FIXTURES["severity"])

    def test_documented_reports_conform_to_the_output_contract(self):
        contract = read(TOOLKIT / "OUTPUT.md")
        examples = re.findall(
            r"^### ([^\n]+)\n\n````markdown\n(.+?)\n````$",
            contract,
            re.MULTILINE | re.DOTALL,
        )
        examples = dict(examples)
        self.assertCountEqual(
            examples, [case["id"] for case in FIXTURES["report_examples"]]
        )
        for case in FIXTURES["report_examples"]:
            with self.subTest(report=case["id"]):
                heading, separator, payload = examples[case["id"]].partition(
                    "\n\n```json\n"
                )
                self.assertEqual(heading, FIXTURES["output_heading"])
                self.assertTrue(separator)
                self.assertTrue(payload.endswith("\n```"))
                report = json.loads(payload.removesuffix("\n```"))
                self.assertCountEqual(report, FIXTURES["output_keys"])
                self.assertEqual(report["base_revision"], case["base_revision"])
                self.assertEqual(report["head_revision"], case["head_revision"])
                self.assertEqual(report["status"], case["status"])
                self.assertEqual(report["execution_mode"], case["execution_mode"])
                self.assertLessEqual(
                    set(report["completed_aspects"]), set(report["selected_aspects"])
                )
                for key in ("criteria", "findings", "notes"):
                    self.assertIsInstance(report[key], list)
                self.assertEqual(len(report["findings"]), case["findings"])
                for finding in report["findings"]:
                    self.assertCountEqual(finding, FIXTURES["finding_keys"])
                    self.assertIn(finding["aspect"], report["completed_aspects"])
                    self.assertIn(finding["severity"], FIXTURES["severity"])
                    self.assertRegex(finding["location"], r"^.+:[1-9]\d*$")
                    self.assertIn(finding["confidence"], range(80, 101))
                    self.assertTrue(finding["issue"].strip())
                    self.assertTrue(finding["fix"].strip())
