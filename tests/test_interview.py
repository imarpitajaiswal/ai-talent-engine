import json
import os
import unittest
from unittest.mock import patch
from types import SimpleNamespace

os.environ["GROQ_API_KEY"] = "synthetic-test-only"
from fastapi.testclient import TestClient
from app.main import app
from app.agent import graph

class InterviewTests(unittest.TestCase):
    def test_three_turn_interview(self):
        questions = [SimpleNamespace(content=f"Question {i}") for i in range(1,4)]
        scores = [SimpleNamespace(content=json.dumps({"technical_depth":s,"communication":s,"problem_solving":s,"critique":f"Feedback {s}"})) for s in (4,6,8)]
        with patch.object(graph, "chat_llm") as interviewer, patch.object(graph, "eval_llm") as evaluator:
            interviewer.invoke.side_effect = questions
            evaluator.invoke.side_effect = scores
            with TestClient(app) as client:
                self.assertEqual(client.get("/").status_code, 200)
                with client.websocket_connect("/ws") as ws:
                    for i in range(1,4):
                        self.assertEqual(ws.receive_json()["content"], f"Question {i}")
                        ws.send_text(f"Answer {i}")
                    final = ws.receive_json()
                    self.assertTrue(final["is_complete"])
                    self.assertEqual(final["scores"], {"technical_depth":6,"communication":6,"problem_solving":6})
                    self.assertIn("Feedback 4", final["critique"])
                    self.assertIn("Feedback 8", final["critique"])
            self.assertEqual(interviewer.invoke.call_count, 3)
            self.assertEqual(evaluator.invoke.call_count, 3)

if __name__ == "__main__":
    unittest.main()
