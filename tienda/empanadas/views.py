from django.shortcuts import render
from empanadas.models import Empanada
from ingredients.models import Ingredient
# Create your views here.
def empanadas(request):
	lesEmpanadas = Empanada.objects.all()
	return render ( request, 'empanadas/empanadas.html',{'empanadas' : lesEmpanadas})
def ingredients(request):
	lesIngredient = Ingredient.objects.all()
	return render ( request, 'empanadas/ingredients.html',{'ingredients' : lesIngredient })