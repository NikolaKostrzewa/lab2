from django.shortcuts import get_object_or_404, render
from .models import SpeedwayItem


def home(request):
    context = {
        "hobby_name": "Żużel – Stal Gorzów",
        "description": "Zapach metanolu, ryk silników i emocje na stadionie im. Edwarda Jancarza.",
    }
    return render(request, 'hobby/home.html', context)


def about(request):
    return render(request, 'hobby/about.html')


def gallery(request):
    items = SpeedwayItem.objects.order_by('-event_date')
    total_count = SpeedwayItem.objects.count()
    context = {
        "items": items,
        "total_count": total_count,
    }
    return render(request, 'hobby/gallery.html', context)


def item_detail(request, item_id):
    item = get_object_or_404(SpeedwayItem, pk=item_id)
    return render(request, 'hobby/item_detail.html', {"item": item})