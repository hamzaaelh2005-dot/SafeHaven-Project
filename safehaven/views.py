from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, get_object_or_404, redirect
from .forms import AnimalForm
from .models import Adoption, Animal, TypeAnimal


def animal_list(request):
    animals = Animal.objects.all()
    types = TypeAnimal.objects.all()

    # Filtrage par nom (recherche)
    query = request.GET.get('q')
    if query:
        animals = animals.filter(nom__icontains=query)

    # Filtrage par type
    type_id = request.GET.get('type')
    if type_id:
        animals = animals.filter(type_animal_id=type_id)

    # Filtrage par âge
    age = request.GET.get('age')
    if age:
        animals = animals.filter(age=age)

    # Filtrage par pays d'origine
    pays = request.GET.get('pays')
    if pays:
        animals = animals.filter(pays_origine__icontains=pays)

    context = {
        'animals': animals,
        'types': types,
    }
    return render(request, 'safehaven/animal_list.html', context)


def animal_detail(request, animal_id):
    animal = get_object_or_404(Animal, id=animal_id)
    return render(request, 'safehaven/animal_detail.html', {'animal': animal})


@login_required(login_url='safehaven:login')
def adopter_animal(request, animal_id):
    animal = get_object_or_404(Animal, id=animal_id)
    if animal.est_adopte:
        messages.warning(request, f"{animal.nom} est déjà adopté.")
        return redirect('safehaven:animal_detail', animal_id=animal.id)

    Adoption.objects.create(
        animal=animal,
        user=request.user,
        nom_adoptant=request.user.get_full_name() or request.user.username,
    )
    animal.est_adopte = True
    animal.save()
    messages.success(request, f"Merci ! L'adoption de {animal.nom} a bien été enregistrée.")
    return redirect('safehaven:animal_list')


@login_required(login_url='safehaven:login')
def liste_adoptions(request):
    if request.user.is_staff:
        adoptions = Adoption.objects.select_related('animal', 'user').all()
    else:
        adoptions = Adoption.objects.select_related('animal', 'user').filter(user=request.user)

    title = 'Gestion des adoptions' if request.user.is_staff else 'Mes adoptions'
    return render(request, 'safehaven/liste_adoptions.html', {'adoptions': adoptions, 'title': title})


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('safehaven:animal_list')
    else:
        form = UserCreationForm()

    return render(request, 'safehaven/signup.html', {'form': form})


@staff_member_required(login_url='safehaven:login')
def ajouter_animal(request):
    if request.method == 'POST':
        form = AnimalForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "L'animal a bien été ajouté.")
            return redirect('safehaven:animal_list')
    else:
        form = AnimalForm()

    return render(request, 'safehaven/animal_form.html', {'form': form, 'title': 'Ajouter un animal'})


@staff_member_required(login_url='safehaven:login')
def modifier_animal(request, animal_id):
    animal = get_object_or_404(Animal, id=animal_id)
    if request.method == 'POST':
        form = AnimalForm(request.POST, instance=animal)
        if form.is_valid():
            form.save()
            messages.success(request, "Les informations de l'animal ont bien été modifiées.")
            return redirect('safehaven:animal_detail', animal_id=animal.id)
    else:
        form = AnimalForm(instance=animal)

    return render(request, 'safehaven/animal_form.html', {'form': form, 'title': "Modifier l'animal"})


@staff_member_required(login_url='safehaven:login')
def supprimer_animal(request, animal_id):
    animal = get_object_or_404(Animal, id=animal_id)
    if request.method == 'POST':
        animal.delete()
        messages.success(request, f"L'animal {animal.nom} a bien été supprimé.")
        return redirect('safehaven:animal_list')
    return redirect('safehaven:animal_list')
