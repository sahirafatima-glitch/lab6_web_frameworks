from django.http import HttpResponse
from django.shortcuts import render
from .models import Message

def home(request):
    # Requirement: homepage that returns "Hello from Django!"
    return HttpResponse("Hello from Django!")

def greet(request, name: str):
    # Requirement: dynamic greeting using Django templates
    return render(request, "greet.html", {"name": name})

def list_messages(request):
    # Requirement: list all Message objects
    messages = Message.objects.all().order_by("id")
    return render(request, "list_messages.html", {"messages": messages})
