# utilisateurs/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import UserRegisterForm 
from django.contrib.auth.decorators import login_required

def accueil(request):
    # Affiche le template accueil.html qui est dans utilisateurs/templates/utilisateurs/
    return render(request, 'utilisateurs/accueil.html')



def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Compte créé pour {username} ! Veuillez vous connecter.')
            return redirect('login') 
    else:
        form = UserRegisterForm()
    

    return render(request, 'registration/register.html', {'form': form})

@login_required 
def profil(request):
    # Si l'utilisateur est connecté, cette vue est exécutée.
    # Nous passons l'objet 'request' directement au template.
    return render(request, 'utilisateurs/profil.html')