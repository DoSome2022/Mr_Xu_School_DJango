from django.db import models

# Create your models here.
class ApplyStateMethods(models.Model):
    apply_state = models.CharField(max_length=30, verbose_name="申請狀態")

    def __str__(self):
        return f"{self.apply_state}"
    
    class Meta:
        verbose_name = "申請狀態"
        verbose_name_plural = verbose_name