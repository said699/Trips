from django.db import models
from django.conf import settings
from datetime import timedelta
from location_field.models.plain import PlainLocationField

class Trip(models.Model):
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    car = models.CharField(max_length=100, verbose_name='Описание машины')
    car_photo = models.ImageField(upload_to='car_photos/%Y/%m/%d', verbose_name='Фото машины')
    assembly_point = PlainLocationField(default='41.2995,69.2401', zoom=12, verbose_name='Точка сбора')
    end_point = PlainLocationField(default='41.2995,69.2401', zoom=12, verbose_name='Конечная точка')
    assembly_point_again = models.BooleanField(default=True, verbose_name='Повезёт ли водитель обратно')
    assembly_date = models.DateTimeField(verbose_name='Дата и время сбора')
    approximate_arrival_time = models.DateTimeField(verbose_name='Примерное время прибытия')
    approximate_time_way = models.DurationField(default=timedelta(hours=1, minutes=20), verbose_name='Примерное время пути')

    @property
    def trip_way(self):
        return f"{self.assembly_point} до {self.end_point}"

    class Meta:
        verbose_name = "Поездка"
        verbose_name_plural = "Поездки"

    def __str__(self):
        return f"{self.creator} - {self.car}"