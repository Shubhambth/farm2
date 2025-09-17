from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
import g4f

def index(request):
    if "chat_history" not in request.session:
        request.session["chat_history"] = []
    return render(request, "idex.html", {"chat_history": request.session["chat_history"]})

def chat_message(request):
    if "chat_history" not in request.session:
        request.session["chat_history"] = []

    user_message = request.POST.get("message")

    # g4f response
    response = g4f.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": user_message}],
    )

    # Update chat history
    history = request.session["chat_history"]
    history.append({"role": "user", "content": user_message})
    history.append({"role": "bot", "content": response})
    request.session["chat_history"] = history
    request.session.modified = True

    # Return only the new messages (partial HTML)
    return render(request, "message.html", {
        "chat_history": history[-2:]  # last user + bot message
    })
