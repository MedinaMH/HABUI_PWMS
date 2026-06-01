from django.shortcuts import render

# Create your views here.

def panel_principal(request):
    return render(request, 'panel_principal.html')