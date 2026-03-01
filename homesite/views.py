from django.http import HttpResponse

def etusivu(request):
    return HttpResponse("Hei maailma! Django toimii 🎉")
