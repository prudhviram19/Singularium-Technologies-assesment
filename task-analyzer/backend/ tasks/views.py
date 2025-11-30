import json
from datetime import datetime
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .scoring import calculate_task_score


@csrf_exempt
def analyze_tasks(request):
    """
    POST /api/tasks/analyze/
    Input: list of tasks (JSON)
    Output: sorted tasks with scores & explanations
    """

    if request.method != "POST":
        return JsonResponse({"error": "POST only"}, status=405)

    try:
        data = json.loads(request.body)
    except:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    enriched_tasks = []

    for t in data:
        try:
            t["due_date"] = datetime.strptime(t["due_date"], "%Y-%m-%d").date()
        except:
            return JsonResponse({"error": f"Invalid date in task: {t}"}, status=400)

        score, explanations = calculate_task_score(t)
        t["score"] = score
        t["explanations"] = explanations

        enriched_tasks.append(t)

    enriched_tasks.sort(key=lambda x: x["score"], reverse=True)

    return JsonResponse(enriched_tasks, safe=False, status=200)


@csrf_exempt
def suggest_tasks(request):
    """
    GET /api/tasks/suggest/
    Returns top 3 recommendations with explanation.
    """

    if request.method != "GET":
        return JsonResponse({"error": "GET only"}, status=405)

    sample_tasks = [
        {
            "title": "Fix login bug",
            "due_date": datetime(2025, 11, 30).date(),
            "importance": 8,
            "estimated_hours": 3,
            "dependencies": []
        },
        {
            "title": "Update landing page",
            "due_date": datetime(2025, 12, 3).date(),
            "importance": 5,
            "estimated_hours": 2,
            "dependencies": []
        },
        {
            "title": "Write release notes",
            "due_date": datetime(2025, 11, 28).date(),
            "importance": 7,
            "estimated_hours": 1,
            "dependencies": []
        },
        {
            "title": "Database migration",
            "due_date": datetime(2025, 12, 10).date(),
            "importance": 9,
            "estimated_hours": 10,
            "dependencies": [1]
        }
    ]

    enriched = []
    for t in sample_tasks:
        score, explanations = calculate_task_score(t)
        t["score"] = score
        t["explanations"] = explanations
        enriched.append(t)

    enriched.sort(key=lambda x: x["score"], reverse=True)

    return JsonResponse(enriched[:3], safe=False)
