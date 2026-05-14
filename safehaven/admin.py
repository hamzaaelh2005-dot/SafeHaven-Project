from django.contrib import admin
from .models import TypeAnimal, Animal, Adoption

@admin.register(TypeAnimal)
class TypeAnimalAdmin(admin.ModelAdmin):
    list_display = ('libelle',)
    search_fields = ('libelle',)

@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    # 'temps_sejour' est ajouté à l'affichage
    list_display = ('nom', 'type_animal', 'age', 'date_acquisition', 'pays_origine', 'temps_sejour_affichage')
    list_filter = ('type_animal', 'pays_origine')
    search_fields = ('nom', 'pays_origine')
    date_hierarchy = 'date_acquisition'
    
    def temps_sejour_affichage(self, obj):
        return f"{obj.temps_sejour} jours"
    temps_sejour_affichage.short_description = "Temps de séjour"

@admin.register(Adoption)
class AdoptionAdmin(admin.ModelAdmin):
    list_display = ('animal', 'nom_adoptant', 'date_adoption')
    list_filter = ('date_adoption',)
    search_fields = ('nom_adoptant', 'animal__nom')
    date_hierarchy = 'date_adoption'
    autocomplete_fields = ['animal'] # Permet de rechercher l'animal facilement lors de l'adoption
