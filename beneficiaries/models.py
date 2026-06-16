from django.db import models

class Beneficiary(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    occupation = models.CharField(max_length=100)
    income = models.DecimalField(max_digits=12, decimal_places=2)

    education = models.CharField(max_length=50,default='school')
    category = models.CharField(max_length=20, default='General')
    disability = models.CharField(
    max_length=10,
    default='no'
)

    recommended_scheme = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name