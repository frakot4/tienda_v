"""
URL configuration for tienda project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from empanadas import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('empanadas/', views.empanadas),
    path('ingredients/', views.ingredients),
    path('empanada/<int:empanada_id>', views.empanada),
    path('ingredients/add', views.FormulaireCreationIngredient), 
    path('ingredients/create', views.creerIngredient),
    path('empanadas/add', views.FormulaireCreationEmpanada),
    path('empanadas/create', views.creerEmpanada),
    path('empanada/<int:empanada_id>/addIngredient', views.ajouterIngredientDsEmpanada),
    path('empanada/<int:empanada_id>/delete/', views.supprimerEmpanada), 
    path('empanada/<int:empanada_id>/update/', views.afficherFormulaireModificationEmpanada),
    path('empanada/<int:empanada_id>/updated/', views.modifierEmpanada),  
    path('ingredient/<int:ingredient_id>/delete/', views.supprimerIngredient), 
    path('ingredient/<int:ingredient_id>/update/', views.afficherFormulaireModificationIngredient),
    path('ingredient/<int:ingredient_id>/updated/', views.modifierIngredient),
    path('empanadas/<int:empanada_id>/deleteIngredient/<int:ligne_id>/', views.supprimerIngredientDansEmpanada),
 
]


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)