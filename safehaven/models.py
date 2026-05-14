from django.conf import settings
from django.db import models
from django.utils import timezone

class TypeAnimal(models.Model):
    libelle = models.CharField(max_length=50, verbose_name="Espèce (ex: Chien, Chat, NAC)")
    description_soins = models.TextField(verbose_name="Description des soins spécifiques")

    def __str__(self):
        return self.libelle

    class Meta:
        verbose_name = "Type d'Animal"
        verbose_name_plural = "Types d'Animaux"


class Animal(models.Model):
    nom = models.CharField(max_length=100, verbose_name="Nom de l'animal")
    type_animal = models.ForeignKey(TypeAnimal, on_delete=models.CASCADE, verbose_name="Type d'animal")
    age = models.PositiveIntegerField(verbose_name="Âge (en années)")
    date_acquisition = models.DateField(verbose_name="Date d'acquisition", default=timezone.now)
    pays_origine = models.CharField(max_length=100, verbose_name="Pays d'origine")
    est_adopte = models.BooleanField(default=False, verbose_name="Déjà adopté")

    def __str__(self):
        return f"{self.nom} ({self.type_animal.libelle})"

    @property
    def temps_sejour(self):
        """Calcule dynamiquement le temps de séjour de l'animal au refuge."""
        if self.date_acquisition:
            delta = timezone.now().date() - self.date_acquisition
            return delta.days
        return 0

    class Meta:
        verbose_name = "Animal"
        verbose_name_plural = "Animaux"
        ordering = ['-date_acquisition']


class Adoption(models.Model):
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, verbose_name="Animal adopté")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Utilisateur adoptant")
    nom_adoptant = models.CharField(max_length=150, verbose_name="Nom complet de l'adoptant")
    date_adoption = models.DateField(verbose_name="Date d'adoption", default=timezone.now)

    def __str__(self):
        return f"Adoption de {self.animal.nom} par {self.nom_adoptant}"

    class Meta:
        verbose_name = "Adoption"
        verbose_name_plural = "Adoptions"
        ordering = ['-date_adoption']
