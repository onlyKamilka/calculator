from django.db import models
from django.conf import settings


class History(models.Model):
    OP_CHOICES = [
        ('add', '+'),
        ('sub', '-'),
        ('mul', '*'),
        ('div', '/'),
        ('pow', '^'),
        ('sqrt', '√'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='history')
    number1 = models.DecimalField(max_digits=40, decimal_places=20)
    number2 = models.DecimalField(max_digits=40, decimal_places=20, null=True, blank=True)
    operation = models.CharField(max_length=10, choices=OP_CHOICES)
    result = models.DecimalField(max_digits=60, decimal_places=30, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.user} {self.operation} {self.number1} {self.number2} -> {self.result} @ {self.timestamp}"
