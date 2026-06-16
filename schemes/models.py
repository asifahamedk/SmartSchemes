from django.db import models

class Scheme(models.Model):
    scheme_name = models.CharField(max_length=150)
    occupation = models.CharField(max_length=100)
    max_income = models.DecimalField(max_digits=12, decimal_places=2)
    min_age = models.IntegerField()
    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.scheme_name