"""Exercise the shipped detectors with synthetic inputs and immutable references."""

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / ".ai/scripts"
SNAPSHOT = "workspace/music-tag-web/_verify/i546.html"
REFERENCE = "workspace/xiaoya-fnos-deploy/sources/xiaoyaDev/all_in_one.sh"
NPM_DOC = "workspace/github-network-timeout-solution/sources/01_docs_npmjs_com.md"


@unittest.skipUnless(shutil.which("perl") and os.name == "posix", "Unix audit job")
class SecurityAuditTests(unittest.TestCase):
    def scan(self, path, data, expected, kind="secrets", scope="worktree"):
        proc = subprocess.run(
            ["perl", SCRIPTS / f"detect-{kind}.pl", "--path", path, "--label", f"{scope}:{path}"],
            input=data if isinstance(data, bytes) else data.encode(), capture_output=True,
        )
        self.assertEqual(proc.returncode, expected, proc.stderr)
        self.assertEqual(proc.stderr, b"")
        return proc.stdout.decode()

    def test_openssh_and_another_match_on_one_line(self):
        algorithm = "sk-" + "ecdsa-sha2-nistp256-cert-v01"
        doc = "webauthn-" + algorithm + "@openssh.com,"
        self.assertEqual(self.scan("doc.md", doc, 0), "")
        self.scan("doc.md", algorithm + "@openssh.com.invalid", 2)
        synthetic = "sk-" + "aB3c" * 7
        output = self.scan("doc.md", doc + " " + synthetic, 2)
        self.assertIn("openai-style-api-key", output)
        self.assertNotIn(synthetic, output)

    def test_member_reference_does_not_mask_a_literal(self):
        member = "m_" + "variableName" * 2
        self.scan("config.cpp", "obj.password = " + member + ";", 0)
        self.scan("config.cpp", 'obj.password = "' + member + '";', 2)
        self.scan("config.ini", "password=" + member, 2)

    def test_html_parameters_are_independent(self):
        first = "<code>?token=short</code>"
        self.scan("configuration.html", first, 0)
        output = self.scan("configuration.html", first + "<code>?token=" + "ab9" * 8 + "</code>", 2)
        self.assertIn("named-secret-literal", output)
        self.assertNotIn("ab9" * 8, output)

    def test_embedded_samples_do_not_hide_a_following_assignment(self):
        synthetic = "Ab9" * 9
        for sample in ('API_KEY="your_sample_key"', "示例（?token=...）后面是中文说明"):
            self.scan("doc.json", json.dumps(sample, ensure_ascii=False), 0)
            text = json.dumps([sample, 'AUTH_TOKEN="' + synthetic + '"'], ensure_ascii=False)
            output = self.scan("doc.json", text, 2, scope="history")
            self.assertIn("named-secret-literal", output)
            self.assertNotIn(synthetic, output)

    def test_changed_snapshot_remains_blocking_in_all_scopes(self):
        synthetic = "eyJ" + ".".join(["aB3c" * 5] * 3)
        for scope in ("worktree", "index", "history"):
            output = self.scan(SNAPSHOT, "\n" * 797 + synthetic, 2, scope=scope)
            self.assertIn(f"{scope}:{SNAPSHOT}:798:json-web-token", output)
            self.assertNotIn(synthetic, output)

    def test_credential_and_risk_checks_remain_active_for_references(self):
        synthetic = "sk-" + "aB3c" * 7
        self.scan(REFERENCE, synthetic, 2)
        self.scan(REFERENCE, "\n" * 1047 + "chmod " + "777 target", 2, "risks")
        self.scan("src/run.sh", "chmod " + "777 target", 2, "risks")
        marker = "-----BEGIN " + "PRIVATE KEY-----"
        self.scan(NPM_DOC, "\n" * 1123 + marker, 2)

    def test_review_is_invalidated_by_any_source_change(self):
        if not (ROOT / REFERENCE).is_file():
            self.skipTest("private workspace not distributed")
        data = (ROOT / REFERENCE).read_bytes()
        output = self.scan(REFERENCE, data, 0, "risks")
        self.assertEqual(output.count("reviewed-reference-worktree:"), 12)
        self.scan(REFERENCE, data + b"\n", 2, "risks")
        self.scan("src/run.sh", data, 2, "risks")

    def test_history_includes_deleted_files_without_echoing_values(self):
        with tempfile.TemporaryDirectory() as directory:
            def git(*args):
                subprocess.run(["git", "-c", "user.name=Audit Test", "-c",
                                "user.email=test@example.invalid", "-c", "commit.gpgsign=false",
                                "-c", "core.hooksPath=/dev/null", *args],
                               cwd=directory, check=True, capture_output=True)

            git("init", "-q")
            synthetic = "sk-" + "aB3c" * 7
            file = Path(directory) / "sample.md"
            file.write_text(synthetic, encoding="utf-8")
            git("add", "sample.md")
            git("commit", "-qm", "synthetic fixture")
            file.unlink()
            git("commit", "-qam", "remove fixture")
            result = subprocess.run(["bash", SCRIPTS / "audit-secrets.sh", "--history"],
                                    cwd=directory, text=True, capture_output=True)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn("history:sample.md:1:openai-style-api-key", result.stdout)
            self.assertNotIn(synthetic, result.stdout + result.stderr)
