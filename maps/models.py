from django.db import models


class MapStyle(models.Model):
    """Модель для хранения стилей карт"""
    name = models.CharField(max_length=200, verbose_name='Название')
    style_json = models.JSONField(verbose_name='JSON стиля')
    is_default = models.BooleanField(default=False, verbose_name='По умолчанию')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Стиль карты'
        verbose_name_plural = 'Стили карт'

    def __str__(self):
        return self.name


