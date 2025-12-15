import json
import unittest
from pathlib import Path

from cv_parser import parse_cv, parse_file


SAMPLE_TEXT = """
Jan Jansen
jan.jansen@example.com
+31 6 12 34 56 78

Samenvatting
Ervaren recruiter met focus op logistiek en productie.

Vaardigheden
sourcing, interviewen, stakeholder management / klantcontact

Werkervaring
Accountmanager - Uitzendbureau Noord (2020-heden)
Recruiter - Flex Talent BV (2017-2020)

Opleiding
HBO Human Resource Management - Hogeschool Rotterdam (2013-2017)

Talen
Nederlands
Engels

Certificeringen
NEN 4400-1
"""


class ParseCvTests(unittest.TestCase):
    def test_parse_cv_extracts_contact_details(self):
        profile = parse_cv(SAMPLE_TEXT)
        self.assertEqual(profile.name, "Jan Jansen")
        self.assertEqual(profile.email, "jan.jansen@example.com")
        self.assertTrue(profile.phone and profile.phone.startswith("+31 6"))

    def test_parse_cv_extracts_sections(self):
        profile = parse_cv(SAMPLE_TEXT)
        self.assertIn("sourcing", profile.skills)
        self.assertTrue(any("Accountmanager" in role for role in profile.experience))
        self.assertTrue(profile.education[0].startswith("HBO Human Resource Management"))
        self.assertIn("Nederlands", profile.languages)
        self.assertIn("NEN 4400-1", profile.certifications)

    def test_parse_file_roundtrip(self):
        path = Path("cv.txt")
        try:
            path.write_text(SAMPLE_TEXT, encoding="utf-8")
            profile = parse_file(path)
        finally:
            if path.exists():
                path.unlink()

        serialized = json.loads(profile.to_json())
        self.assertEqual(serialized["name"], "Jan Jansen")
        self.assertIn("klantcontact", profile.skills[-1])


if __name__ == "__main__":
    unittest.main()
