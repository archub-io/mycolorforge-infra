"""Run with: python3 -m unittest discover -s tests"""

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SECRETS_RULE = re.compile(r"""^\s*-\s*["']?secrets["']?\s*$|resources:.*\bsecrets\b""", re.MULTILINE)


def cluster_roles():
    for path in sorted(REPO.rglob("*.yaml")):
        for document in re.split(r"^---\s*$", path.read_text(), flags=re.MULTILINE):
            if re.search(r"^kind:\s*ClusterRole\s*$", document, re.MULTILINE):
                yield path.relative_to(REPO), document


class ClusterRoleTest(unittest.TestCase):
    def test_should_not_grant_secrets_when_role_is_cluster_wide(self):
        offenders = [str(path) for path, document in cluster_roles() if SECRETS_RULE.search(document)]

        self.assertEqual([], offenders)


if __name__ == "__main__":
    unittest.main()
