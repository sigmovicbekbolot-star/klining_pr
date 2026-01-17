from django.shortcuts import render

def branch_list(request):
    # Заглушка — список филиалов
    return render(request, 'branches/list.html')
