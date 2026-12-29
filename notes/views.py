from django.shortcuts import redirect, render

from .models import Note


def index(request):
    """Список нотаток і форма додавання нової."""
    if request.method == "POST":
        text = request.POST.get("text", "").strip()
        if text:
            Note.objects.create(text=text)
        return redirect("index")
    return render(request, "notes/index.html", {"notes": Note.objects.all()})
