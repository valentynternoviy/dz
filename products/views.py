from django.http import HttpResponse

def index(request):
    return HttpResponse("Це головна сторінка розділу 'Товари'.")