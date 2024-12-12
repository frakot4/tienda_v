from django.forms import ModelForm
from empanadas.models import Ingredient, Empanada

class IngredientForm(ModelForm):
    class Meta:
        model = Ingredient
        fields = ['nomIngredient']
class EmpanadaForm(ModelForm):
    class Meta:
        model = Empanada
        fields = ['nomEmpanada','prix']

#from django import forms
#class IngredientForm(forms.Form):
#   nomIngredient = forms .Charfield(label='nom ingredient', max_length=50)