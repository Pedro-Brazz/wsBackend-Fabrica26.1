from django import forms
from .models import Trainer, Pokemon

class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = ['name']

class PokemonForm(forms.ModelForm):
    class Meta:
        model = Pokemon
        fields = ['name', 'type', 'level', 'trainer']