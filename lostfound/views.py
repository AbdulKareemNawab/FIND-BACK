from django.shortcuts import render, redirect
from .models import Item


def home(request):

    if request.method == "POST":

        item_name = request.POST.get("item_name")
        location = request.POST.get("location")
        description = request.POST.get("description")
        status = request.POST.get("status")
        photo = request.FILES.get("photo")

        Item.objects.create(
            item_name=item_name,
            location=location,
            description=description,
            status=status,
            photo=photo
        )

        return redirect("home")

    items = Item.objects.all()

    return render(request, "lostfound/home.html", {"items": items})