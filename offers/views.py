# my_django_repo/offers/views.py
from django.http import HttpResponse

def index(request):
    return HttpResponse("Це сторінка спеціальних пропозицій.")