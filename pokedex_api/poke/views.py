from django.shortcuts import render, redirect, get_object_or_404
from .models import Pokemon
from .models import PokemonForm

def pokemon_list(request):
    #Lista todos os pokémons cadastrados.
    pokemons = Pokemon.objects.all()
    return render(request, 'poke/pokemon_list.html', {'pokemons': pokemons})

def pokemon_create(request):
    #Cria um novo pokémon.
    form = PokemonForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('pokemon_list')
    return render(request, 'poke/pokemon_form.html', {'form': form})

def pokemon_update(request, id):
    #Atualiza um pokémon existente.
    pokemon = get_object_or_404(Pokemon, id=id)
    form = PokemonForm(request.POST or None, instance=pokemon)
    if form.is_valid():
        form.save()
        return redirect('pokemon_list')
    return render(request, 'poke/pokemon_form.html', {'form': form})

def pokemon_delete(request, id):
    #Remove um pokémon do banco.
    pokemon = get_object_or_404(Pokemon, id=id)
    pokemon.delete()
    return redirect('pokemon_list')

# Create your views here.
