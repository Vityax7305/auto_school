from django.db import models

class UploadedFile(models.Model):
    title = models.CharField("Название", max_length=200)
    file = models.FileField("Файл", upload_to='uploads/')
    uploaded_at = models.DateTimeField("Дата загрузки", auto_now_add=True)

    class Meta:
        verbose_name = "Загруженный файл"
        verbose_name_plural = "Загруженные файлы"

    def __str__(self):
        return self.title