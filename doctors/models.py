from django.db import models

class Doctor(models.Model):
    full_name = models.CharField(max_length=100, default='Неизвестный доктор')
    email = models.EmailField(default='unknown@example.com')
    phone = models.CharField(max_length=20, default='0000000000')
    specialization = models.CharField(max_length=100, default='Неизвестно')
    address = models.TextField(default='Не указан')
    gender = models.CharField(max_length=10, default='Неизвестно')

    def __str__(self):
        return self.full_name
