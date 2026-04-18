from django.db import models

# Create your models here.



class Telefon(models.Model):
    name = models.CharField(max_length=200)
    narx = models.IntegerField()

    def __str__(self):
        return f"{self.name} {self.narx}"
        



class Noutbook(models.Model):
    name = models.CharField(max_length=200)
    narx = models.IntegerField()

    def __str__(self):
        return f"{self.name} {self.narx}"


class Televizor(models.Model):
    narx = models.CharField(max_length=200)
    brend = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.narx} {self.brend}"



class Student(models.Model):
    ism = models.CharField(max_length=200)
    age = models.IntegerField()
    grux = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.ism} {self.age}"