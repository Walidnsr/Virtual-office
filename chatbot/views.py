import json
import os

import cohere
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render

# Clé Cohere lue depuis l'environnement (voir .env.example)
COHERE_API_KEY = os.environ.get("COHERE_API_KEY", "")

def chatbot_view(request):
    return render(request, 'chatbot/chatbot.html')

@csrf_exempt
def chatbot_response(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            user_message = data.get("message", "")

            if not user_message:
                return JsonResponse({"error": "Message vide"}, status=400)

            if not COHERE_API_KEY:
                return JsonResponse({"error": "COHERE_API_KEY manquante (voir .env.example)"}, status=503)

            response = cohere.Client(COHERE_API_KEY).chat(
                message=user_message,
                model="command" 
            )

            bot_message = response.text 

            return JsonResponse({"message": bot_message})

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Requête invalide"}, status=400)
