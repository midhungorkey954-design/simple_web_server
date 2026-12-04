from django.shortcuts import render

# Create your views here.
def webserver_view(request):
    return render(request, 'simple_webserver/webserver.html')