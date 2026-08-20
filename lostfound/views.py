from django.contrib import messages
from django.http import request
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Item
from django.contrib.auth.models import User
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required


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
            photo=photo,
            reported_by=request.user
        )

        messages.success(
            request,
            "Item reported successfully!"
        )

        return redirect("home")

    search_query = request.GET.get("search", "")
    status_filter = request.GET.get("status", "")

    items = Item.objects.all()

    if search_query:
        items = items.filter(
            Q(item_name__icontains=search_query)
            | Q(location__icontains=search_query)
            | Q(description__icontains=search_query)
        )

    if status_filter:
        items = items.filter(status=status_filter)

    return render(
        request,
        "lostfound/home.html",
        {
            "items": items,
            "search_query": search_query,
            "status_filter": status_filter,
        }
    )



@login_required
def edit_item(request, item_id):

    item = get_object_or_404(
        Item,
        id=item_id,
        reported_by=request.user
    )

    if request.method == "POST":

        item.item_name = request.POST.get("item_name")
        item.location = request.POST.get("location")
        item.description = request.POST.get("description")
        item.status = request.POST.get("status")

        if request.FILES.get("photo"):
            item.photo = request.FILES.get("photo")

        item.save()
        messages.success(
    request,
    "Item updated successfully!"
)
        return redirect("home")

    return render(
        request,
        "lostfound/edit_item.html",
        {"item": item}
    )
@login_required
def delete_item(request, item_id):

    item = get_object_or_404(
        Item,
        id=item_id,
        reported_by=request.user
    )

    if request.method == "POST":
        item.delete()
        messages.success( request, "Item deleted successfully!" )
        return redirect("home")

    return render(
        request,
        "lostfound/delete_item.html",
        {"item": item}
    )
@login_required
def resolve_item(request, item_id):

    item = get_object_or_404(
        Item,
        id=item_id,
        reported_by=request.user
    )

    if request.method == "POST":
        item.resolution_status = "Resolved"
        item.save()
    messages.success(
    request,
    "Item marked as resolved!"
)
    return redirect("home")



def register(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():

            return render(
                request,
                "lostfound/register.html",
                {
                    "error": "Username already exists. Please choose another username."
                }
            )

        user = User.objects.create_user(
            username=username,
            password=password
        )

        login(request, user)

        return redirect("home")

    return render(
        request,
        "lostfound/register.html"
    )
def login_view(request):

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect("login")
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("home")

        return render(
            request,
            "lostfound/login.html",
            {
                "error": "Invalid username or password."
            }
        )

    return render(
        request,
        "lostfound/login.html"
    )
def logout_view(request):

    logout(request)

    return redirect("home")
@login_required
def my_reports(request):

    items = Item.objects.filter(
        reported_by=request.user
    ).order_by("-date_reported")

    return render(
        request,
        "lostfound/my_reports.html",
        {
            "items": items,
        }
    )