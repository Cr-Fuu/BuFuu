from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Producto  # Asegúrate de que 'Producto' esté correctamente importado desde el modelo

# Formulario de registro de usuario
class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(label='Correo Electrónico')

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        labels = {
            'username': 'Nombre de Usuario'
        }

# Formulario personalizado de creación de usuario
class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Este correo ya está registrado.")
        return email

# Formulario para agregar o editar productos (lo que faltaba agregar)
class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'precio', 'imagen', 'estrellas']  # Los campos que el admin puede modificar
        labels = {
            'nombre': 'Nombre del Producto',
            'precio': 'Precio',
            'estrellas': 'Calificación (de 0 a 5)',
        }
