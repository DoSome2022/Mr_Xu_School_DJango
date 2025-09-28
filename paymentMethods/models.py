from django.db import models

# Create your models here.

class PaymentMethods(models.Model):
    payment_method = models.CharField(max_length=30, verbose_name="付款方式")

    def __str__(self):
        return f"{self.payment_method}"
    
    class Meta:
        verbose_name = "付款方式"
        verbose_name_plural = "付款方式"