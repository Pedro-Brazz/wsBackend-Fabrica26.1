from django.shortcuts import render, redirect, get_object_or_404
from .models import Pokemon
from .forms import PokemonForm
import requests
from django.contrib.auth.decorators import login_required

@login_required
def pokemon_list(request):
    # Lista todos os pokémons cadastrados no banco.
    pokemons = Pokemon.objects.all()
    return render(request, 'poke/pokemon_list.html', {'pokemons': pokemons})

@login_required
def pokemon_create(request):
    form = PokemonForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        name_digitado = form.cleaned_data['name']
        dados_api = buscar_pokemon(name_digitado)

        if dados_api:
            pokemon = form.save(commit=False)
            pokemon.name = dados_api['name']
            pokemon.type = dados_api['type']
            pokemon.image_url = dados_api['sprite'] # SALVA O LINK DA IMAGEM AQUI
            pokemon.save()
            return redirect('pokemon_list')
        else:
            form.add_error('name', 'Pokémon não encontrado na PokeAPI!')

    return render(request, 'poke/pokemon_form.html', {'form': form})

@login_required
def pokemon_update(request, id):
    pokemon = get_object_or_404(Pokemon, id=id)
    form = PokemonForm(request.POST or None, instance=pokemon)
    if form.is_valid():
        form.save()
        return redirect('pokemon_list')
    return render(request, 'poke/pokemon_form.html', {'form': form})

@login_required
def pokemon_delete(request, id):
    pokemon = get_object_or_404(Pokemon, id=id)
    pokemon.delete()
    return redirect('pokemon_list')

def buscar_pokemon(name):
    url = f"https://pokeapi.co/api/v2/pokemon/{name.lower().strip()}"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            return {
                'name': data['name'],
                'type': data['types'][0]['type']['name'],
                'sprite': data['sprites']['front_default'],
            }
    except Exception as e:
        print(f"Erro na API: {e}")
        return None
    return None

# Create your views here.
