from django.shortcuts import render
<<<<<<< HEAD
from empanadas.models import Empanada
from ingredients.models import Ingredient
=======
from empanadas.models import *


>>>>>>> fd15138958b28253580b9d7cf268eceed4ad24fd
# Create your views here.
def empanadas(request):
	lesEmpanadas = Empanada.objects.all()
	return render ( request, 'empanadas/empanadas.html',{'empanadas' : lesEmpanadas})
def ingredients(request):
	lesIngredient = Ingredient.objects.all()
	return render ( request, 'empanadas/ingredients.html',{'ingredients' : lesIngredient })