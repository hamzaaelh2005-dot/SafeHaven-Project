from django import forms
from .models import Animal


class AnimalForm(forms.ModelForm):
    class Meta:
        model = Animal
        fields = ['nom', 'type_animal', 'age', 'date_acquisition', 'pays_origine']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'type_animal': forms.Select(attrs={'class': 'form-select'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'date_acquisition': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'pays_origine': forms.TextInput(attrs={'class': 'form-control'}),
        }
