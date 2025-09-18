from django.shortcuts import render

from django.shortcuts import render
from django.http import JsonResponse
import openai
from django.conf import settings
from app.models import ChargeStation  # Import your charging station model

def ai_chat(request):
    if request.method == "POST":
        user_message = request.POST.get("message")

        # AI Response
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": user_message}],
            api_key=settings.OPENAI_API_KEY
        )
        ai_reply = response["choices"][0]["message"]["content"]

        return JsonResponse({"reply": ai_reply})

    return render(request, "ai_chat.html")


