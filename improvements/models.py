from django.db import models


class members(models.Model):
    firstname = models.CharField(max_length=20)
    lastname = models.CharField(max_length=20)
    age = models.PositiveIntegerField()
    email = models.EmailField()



