from django.db import models
from doctors.models import Doctor

class Patient(models.Model):
    full_name = models.CharField("ФИО", max_length=100, default="Белгисиз пациент")
    phone = models.CharField("Телефон", max_length=20, default="0000000000")
    address = models.TextField("Адрес", default="Белгисиз")
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, verbose_name="Врач", null=True)
    appointment_date = models.DateField("Дата записи", null=True)
    appointment_time = models.TimeField("Время записи", null=True)
    birth_date = models.DateField("Дата рождения", null=True)
    complaint = models.TextField("Жалобы", default="Жок")

    def __str__(self):
        return f"{self.full_name} ({self.doctor})"
