import json
import unittest
from unittest.mock import patch

from app import ABSTAIN, answer, generate, retrieve

class RagTests(unittest.TestCase):
    def test_retrieval(self):
        self.assertEqual(retrieve("What is the backup retention?")[0]["title"], "Backup retention")

    def test_grounded_quote_and_citation(self):
        reply = answer("How long are production backups retained?")
        self.assertIn("35 days", reply["answer"])
        self.assertIn(f'[{reply["sources"][0]["id"]}]', reply["answer"])

    def test_out_of_scope(self):
        self.assertEqual(answer("Who won the cricket world cup?")["answer"], ABSTAIN)

    def test_empty(self):
        self.assertEqual(answer("what is it")["mode"], "abstained")

    @patch("app.generate", side_effect=TimeoutError)
    def test_unavailable_model_fallback(self, _):
        self.assertEqual(answer("Canary promotion criteria", "demo-model")["mode"], "extractive")

    @patch("app.urlopen")
    def test_invalid_model_citation_is_rejected(self, mock_open):
        mock_open.return_value.__enter__.return_value.read.return_value = json.dumps({
            "message": {"content": json.dumps({"sentences": [{"text": "Claim", "source": "S999"}]})}
        }).encode()
        self.assertIsNone(generate("backup retention", retrieve("backup retention"), "demo-model"))

if __name__ == "__main__":
    unittest.main()
