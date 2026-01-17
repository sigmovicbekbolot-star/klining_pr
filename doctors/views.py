# doctors/views.py
from django.shortcuts import render, redirect
from .models import Doctor
from .forms import DoctorForm

# Список всех врачей
def doctor_list(request):
    doctors = Doctor.objects.all()  # Получаем всех врачей из базы
    return render(request, 'doctors/doctor_list.html', {'doctors': doctors})

# Добавление нового врача
def doctor_add(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST)  # Создаём форму с данными из POST
        if form.is_valid():  # Проверяем корректность данных
            form.save()  # Сохраняем нового врача в базу
            return redirect('doctor_list')  # Перенаправляем на список врачей
    else:
        form = DoctorForm()  # Создаём пустую форму для GET запроса
    return render(request, 'doctors/doctor_form.html', {'form': form})
