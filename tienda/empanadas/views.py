from django.shortcuts import render, redirect
from empanadas.models import *
from empanadas.forms import *
from django.contrib.auth.models import User

def empanadas(request):
	lesEmpanadas = Empanada.objects.all()
	return render ( request, 'empanadas/empanadas.html',{'empanadas' : lesEmpanadas})
def ingredients(request):
	user=None
	if request.user.is_staff:
		lesIngredient = Ingredient.objects.all()
		user = User.objects.get(id=request.user.id)
		return render(request, 'empanadas.ingredient.html', {'ingredient' : lesIngredient, 'user' : user})
	elif request.user.is_authenticated:
		return redirect('/empanadas')
	else:
		return redirect('/login')
def empanada(request, empanada_id):
	laEmpanada = Empanada.objects.get( idEmpanada = empanada_id)
	compo = Composition.objects.filter(empanada = empanada_id)
	lesIngredient = Ingredient.objects.all()
	return render (request, 'empanadas/empanada.html', {'empanada' : laEmpanada, 'compoInHtml' : compo, 'Ingredient' : lesIngredient})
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
        Empa.prix = prixEmpa
        Empa.image = request.FILES['image']  
        Empa.save()
        return render(request, 'empanadas/traitementFormulaireCreationEmpanada.html', {'nom': nomEmpa, 'prix' : prixEmpa},)
    else:
        return render(request, 'empanadas/formulaireNonValide.html', {'erreurs': form.errors})
def ajouterIngredientDsEmpanada(request, empanada_id):
	form = CompositionForm(request.POST)
	if form.is_valid():
		ingr = form.cleaned_data['ingredient']
		qt = form.cleaned_data['quantite']
		emp = Empanada.objects.get(idEmpanada=empanada_id)
		recherche = Composition.objects.filter(empanada=empanada_id, ingredient=ingr.idIngredient)
		if recherche.count()>0:
			ligne = recherche.first()
		else:
			ligne = Composition()
			ligne.ingredient = ingr
			ligne.empanada = emp
		ligne.quantite = qt
		ligne.save()
		return redirect('/empanada/%d' % empanada_id)
	else:
		return render(request, 'empanadas/formulaireNonValide.html', {'erreurs' : form.errors},)
def supprimerEmpanada(request, empanada_id):
	laEmpanada = Empanada.objects.get(idEmpanada=empanada_id)
	laEmpanada.delete()
	return redirect('/empanadas/')
def afficherFormulaireModificationEmpanada(request, empanada_id):
	emp = Empanada.objects.get(idEmpanada= empanada_id)
	return render(request, 'empanadas/formulaireModificationEmpanada.html', {'empanada' : emp})
def modifierEmpanada(request, empanada_id):
    emp = Empanada.objects.get(idEmpanada=empanada_id)
    form = EmpanadaForm(request.POST, request.FILES, instance=emp)
    
    if form.is_valid():
        if 'image' in request.FILES:
            emp.image = request.FILES['image']
        form.save()
        return redirect('/empanada/%d' % empanada_id)
    else:
        return render(request, 'empanadas/formulaireNonValide.html', {'erreurs': form.errors})
def supprimerIngredient(request, ingredient_id):
	Ingr = Ingredient.objects.get(idIngredient= ingredient_id)
	Ingr.delete()
	return redirect('/ingredients/')
def afficherFormulaireModificationIngredient(request, ingredient_id):
	ing = Ingredient.objects.get(idIngredient= ingredient_id)
	return render(request, 'empanadas/formulaireModificationIngredient.html', {'ingredient' : ing})
def modifierIngredient(request, ingredient_id):
	Ingr = Ingredient.objects.get(idIngredient=ingredient_id)
	form = IngredientForm(request.POST, instance=Ingr)
	if form.is_valid():
		form.save()
		return redirect('/ingredients/')
	else:
		return render(request, 'empanadas/formulaireNonValide.html', {'erreurs': form.errors})
def supprimerIngredientDansEmpanada(request, empanada_id, ligne_id):
    Comp = Composition.objects.get(idComposition=ligne_id)
    Empa = Empanada.objects.get(idEmpanada=empanada_id)
    Comp.delete()
    return redirect('/empanada/%d' % empanada_id)