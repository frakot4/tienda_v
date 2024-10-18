from django.shortcuts import render
from empanadas.models import Empanada
from ingredient.models import ingredients
# Create your views here.
def empanadas(request):
	lesEmpanadas = Empanada.objects.all()
	return render ( request, 'empanadas/empanadas.html',{'empanadas' : lesEmpanadas})
def ingredient(request):
	lesIngredient = Ingredients.objects.all()
	return render ( request, 'ingredients/ingredients.html',{'ingredients' : lesIngredients })