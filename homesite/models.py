from django.db import models


class Pesa(models.Model):
    nimi = models.CharField(max_length=100)
    sijainti = models.CharField(max_length=200)
    perustettu = models.DateField()

    def __str__(self):
        return self.nimi


class Kaynti(models.Model):
    pesa = models.ForeignKey(Pesa, on_delete=models.CASCADE, related_name="kaynnit")
    paivamaara = models.DateField()
    lampotila = models.IntegerField()
    hunajamaara_kg = models.DecimalField(max_digits=5, decimal_places=2)
    kuningatar_nahty = models.BooleanField(default=False)
    muistiinpanot = models.TextField(blank=True)

    def __str__(self):
        return f"{self.pesa.nimi} - {self.paivamaara}"
