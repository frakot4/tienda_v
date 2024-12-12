from django.shortcuts import render
from empanadas.models import *
def empanadas(request):
	lesEmpanadas = Empanada.objects.all()
	return render ( request, 'empanadas/empanadas.html',{'empanadas' : lesEmpanadas})
def ingredients(request):
	lesIngredient = Ingredient.objects.all()
	return render ( request, 'empanadas/ingredients.html',{'ingredients' : lesIngredient })
def empanada(request, empanada_id):
	laEmpanada = Empanada.objects.get( idEmpanada = empanada_id)
	compo = Composition.objects.filter(empanada = empanada_id)
	return render (request, 'empanadas/empanada.html', {'empanada' : laEmpanada, 'compoInHtml' : compo})	