from django.shortcuts import render
from empanadas.models import *
from empanadas.forms import *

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
def FormulaireCreationIngredient(request):
	return render (request, 'empanadas/FormulaireCreationIngredient.html')
def creerIngredient(request):
	form = IngredientForm(request.POST)
	if form.is_valid():
		nomIngr = form.cleaned_data['nomIngredient']
		ingr = Ingredient()
		ingr.nomIngredient=nomIngr
		ingr.save()
		return render(request, 'empanadas/traitementFormulaireCreationIngredient.html', {'nom' : nomIngr},)
	else:
		return render(request, 'empanadas/formulaireNonValide.html',{'erreurs' : form.errors},)


def FormulaireCreationEmpanada(request):
	return render (request, 'empanadas/FormulaireCreationEmpanada.html')
def creerEmpanada(request):
    form = EmpanadaForm(request.POST)
    if form.is_valid():
        nomEmpa = form.cleaned_data['nomEmpanada']
        prixEmpa = form.cleaned_data['prix'] 
        Empa = Empanada()
        Empa.nomEmpanada = nomEmpa
        Empa.prix = prixEmpa  # Ajouter la valeur du prix
        Empa.save()
        return render(request, 'empanadas/traitementFormulaireCreationEmpanada.html', {'nom': nomEmpa})
    else:
        return render(request, 'empanadas/formulaireNonValide.html', {'erreurs': form.errors})
