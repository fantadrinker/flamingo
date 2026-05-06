from django.db import models

# Create your models here.
class Ingredient(models.Model):
    name = models.CharField() # e.g. Apple, Cabbage, cooked cabbage


class Action(models.Model):
    name = models.CharField() # not sure if we use this
    ActionType = models.TextChoices("Chop", "Fry", "Peel")
    ingredient = models.ForeignKey(Ingredient, on_delete=models.DO_NOTHING)

    metadata = models.CharField() # json representation of metadata, e.g. how fine do you want an ingredient to be chopped into

    is_final_step = models.BooleanField()

    next_action = models.ForeignKey("self", on_delete=models.CASCADE)


class Recipe(models.Model):
    name = models.CharField() # name of the dishes, like stir fry beef and broccoli

    start_action = models.ForeignKey(Action, on_delete=models.CASCADE)

