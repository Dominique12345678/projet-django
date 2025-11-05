# users/forms.py (si vous créez une app 'users')

from django.contrib.auth.forms import UserCreationForm

class UserRegisterForm(UserCreationForm):
    # Ajoutez des champs personnalisés ici si nécessaire, 
    # sinon UserCreationForm suffit pour username et password.
    class Meta(UserCreationForm.Meta):
        fields = UserCreationForm.Meta.fields # ou listez vos champs