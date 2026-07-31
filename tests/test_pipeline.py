import unittest

from lead_intelligence.domain_validation import normalize_url, classify_url_status
from lead_intelligence.technical_analysis import evaluate_security


class PipelineTests(unittest.TestCase):
    def test_normalize_url_adds_https(self):
        self.assertEqual(normalize_url("example.com"), "https://example.com")

    def test_classify_url_status_handles_empty_value(self):
        self.assertEqual(classify_url_status(""), "Sem Site")

    def test_security_evaluation_marks_http_as_insecure(self):
        self.assertEqual(evaluate_security("http://example.com"), "Sem SSL / Inseguro")


if __name__ == "__main__":
    unittest.main()
