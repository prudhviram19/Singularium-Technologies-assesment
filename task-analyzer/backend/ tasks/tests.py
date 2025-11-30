from django.test import TestCase
from datetime import date, timedelta
from .scoring import calculate_task_score


class ScoringTests(TestCase):

    def test_overdue_task_priority(self):
        task = {
            "title": "Test",
            "due_date": date.today() - timedelta(days=1),
            "importance": 5,
            "estimated_hours": 3,
            "dependencies": []
        }
        score, _ = calculate_task_score(task)
        self.assertTrue(score > 100)

    def test_quick_win_bonus(self):
        task = {
            "title": "Quick",
            "due_date": date.today() + timedelta(days=3),
            "importance": 5,
            "estimated_hours": 1,
            "dependencies": []
        }
        score, _ = calculate_task_score(task)
        self.assertTrue(score > 50)

    def test_dependency_bonus(self):
        task = {
            "title": "Blocker",
            "due_date": date.today() + timedelta(days=5),
            "importance": 5,
            "estimated_hours": 3,
            "dependencies": [1]
        }
        score, _ = calculate_task_score(task)
        self.assertTrue(score > 40)
