from django.shortcuts import render

# Create your views here.

def index(request):
    # Renderiza a página base que vai carregar o React
    return render(request, 'app_react/index.html')
