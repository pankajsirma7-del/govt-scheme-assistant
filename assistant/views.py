import json
import logging
from django.core.cache import cache
from django.http import JsonResponse
from django.shortcuts import render
from .rag import get_answer

def home(request):
    return render(request, "index.html")

def too_many(request):
    key = "rate:" + request.META.get("REMOTE_ADDR", "")
    cache.add(key, 0, 60)  # the count resets after 60 seconds
    return cache.incr(key) > 5

def ask(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST only"}, status=405)
    if too_many(request):
        return JsonResponse({"error": "Too many questions. Wait a minute."}, status=429)

    try:
        question = json.loads(request.body)["question"].strip()
    except (ValueError, KeyError, TypeError, AttributeError):
        return JsonResponse({"error": "Invalid request."}, status=400)

    if not question or len(question) > 300:
        return JsonResponse({"error": "Use 1 to 300 characters."}, status=400)

    try:
        answer, sources = get_answer(question)
    except Exception:
        logging.exception("Answer failed")
        return JsonResponse({"error": "Service unavailable. Try again."}, status=503)

    return JsonResponse({"answer": answer, "sources": sources})