from django.http import HttpResponse

def home(request):
    return HttpResponse(
        "<h1>¡AgroDjango está funcionando!</h1>"
        "<p>Mi proyecto Django está desplegado correctamente.</p>"
    )