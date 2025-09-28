from django.db import models

# Create your models here.
class ServerMethods(models.Model):
    server_type = models.CharField(max_length=30, verbose_name="服務類型")

    def __str__(self):
        return f"{self.server_type}"
    
    class Meta:
        verbose_name = "服務類型"
        verbose_name_plural = "服務類型"