from django import forms
from .models import Product, Category
from django.contrib.auth.forms import AuthenticationForm




class LoginForm(AuthenticationForm):
    def __init__(self, request = ..., *args, **kwargs):
        super().__init__(request, *args, **kwargs)
        self.fields['username'].widget.attrs.update({'class':'form-control'})
        self.fields['password'].widget.attrs.update(
            {
                'class':'form-control',
                'placeholder': 'Password'
                }
            )





class ProductForm (forms.ModelForm):


    class Meta:
        model = Product
        fields = '__all__'

        labels = {
            'name':'Nombre del Producto',
            'description' : 'Descripcion',
            'stock': 'Cantidad de stock',
            'price': 'Precio unitario',
            'category': 'Categoria'
        }

        widgets = {
            'name' : forms.TextInput(
                attrs={
                    'class':'form-control runded-pill'
                      }
                ),
            'description' : forms.Textarea(
                attrs={
                    'class':'form-control runded-pill', 'rows': 3
                      }
                ),

            'stock' : forms.NumberInput(
                attrs={
                    'class':'form-control runded-pill'
                      }
                ),
            'price' : forms.NumberInput(
                attrs={
                    'class':'form-control runded-pill', 'step': '0.01'
                      }
                ),
            'category' : forms.Select(
                attrs={
                    'class':'form-control runded-pill'
                      }
                ),
            
        }