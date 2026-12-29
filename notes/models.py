from django.db import models


class Note(models.Model):
    """Нотатка: текст і час створення."""
    text = models.CharField("Текст", max_length=200)
    created_at = models.DateTimeField("Створено", auto_now_add=True)
    done = models.BooleanField("Виконано", default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.text
