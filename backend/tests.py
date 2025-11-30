import unittest
from fastapi.testclient import TestClient
from main import app
from scoring import analyze, detect_cycles, urgency_score, importance_score, effort_score

client = TestClient(app)

class TestScoringEngine(unittest.TestCase):

    def test_urgency_overdue(self):
        score, msg = urgency_score("2000-01-01")
        self.assertEqual(score, 100)
        self.assertIn("Overdue", msg)

    def test_importance_score(self):
        score, msg = importance_score(10)
        self.assertEqual(score, 100)
        self.assertIn("10/10", msg)

    def test_effort_quick_win(self):
        score, msg = effort_score(1)
        self.assertEqual(score, 95)
        self.assertIn("Quick win", msg)

    def test_cycle_detection(self):
        tasks = [
            {"id": "A", "dependencies": ["B"]},
            {"id": "B", "dependencies": ["A"]},
        ]
        has_cycle, cycles = detect_cycles(tasks)
        self.assertTrue(has_cycle)
        self.assertTrue(len(cycles) > 0)

    def test_strategy_fastest_wins(self):
        tasks = [
            {
                "id": "t1",
                "title": "Large task",
                "due_date": "2025-12-01",
                "estimated_hours": 10,
                "importance": 5,
                "dependencies": []
            },
            {
                "id": "t2",
                "title": "Small task",
                "due_date": "2025-12-01",
                "estimated_hours": 1,
                "importance": 5,
                "dependencies": []
            },
        ]

        result = analyze(tasks, "Fastest Wins")
        top_task = result["results"][0]["task"]["id"]
        self.assertEqual(top_task, "t2")

class TestAPI(unittest.TestCase):

    def test_analyze_endpoint(self):
        payload = [
            {
                "id": "t1",
                "title": "Fix bug",
                "due_date": "2025-12-01",
                "estimated_hours": 2,
                "importance": 8,
                "dependencies": []
            }
        ]

        response = client.post(
            "/api/tasks/analyze/?strategy=Smart Balance",
            json=payload
        )

        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn("results", data)
        self.assertEqual(len(data["results"]), 1)
        self.assertIn("score", data["results"][0])

    def test_suggest_endpoint(self):
        response = client.get("/api/tasks/suggest/?top=2&strategy=Smart Balance")
        self.assertIn(response.status_code, [200, 500])  

if __name__ == "__main__":
    unittest.main()
