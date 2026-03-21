from django.db import models

class Trainer(models.Model):
    #Representa um treinador de Pokémon.
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Pokemon(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=100)
    level = models.IntegerField(default=1)
    image_url = models.URLField(max_length=500, null=True, blank=True)
    
    trainer = models.ForeignKey(Trainer, on_delete=models.CASCADE, related_name='pokemons')

    def __str__(self):
        return f"{self.name} (Lvl {self.level})"

    def __str__(self):
        return f"{self.name} (Lvl {self.level})"
# Create your models here.
