from django.shortcuts import render, redirect
from .models import Name
from .forms import NameForm

def index(request):
    # Если форма была отправлена
    if request.method == 'POST':
        form = NameForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = NameForm()
    
    # Получаем все сохраненные имена
    names = Name.objects.all().order_by('-created_at')
    
    return render(request, 'namesapp/index.html', {
        'form': form,
        'names': names
    })