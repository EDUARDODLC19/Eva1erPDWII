from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarea
from .forms import TareaForm

# 📄 READ: Lista de tareas
def lista_tareas(request):
    tareas = Tarea.objects.all().order_by('-fecha_creacion')
    return render(request, 'tasks/task_list.html', {'tareas': tareas})

# 👀 READ: Detalle de una tarea
def detalle_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)
    return render(request, 'tasks/task_detail.html', {'tarea': tarea})

# ➕ CREATE: Crear una nueva tarea
def crear_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_tareas')
    else:
        form = TareaForm()
    return render(request, 'tasks/task_form.html', {'form': form, 'accion': 'Crear'})

# ✏️ UPDATE: Editar tarea
def editar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            return redirect('lista_tareas')
    else:
        form = TareaForm(instance=tarea)
    return render(request, 'tasks/task_form.html', {'form': form, 'accion': 'Editar'})

# 🗑️ DELETE: Eliminar tarea
def eliminar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)
    if request.method == 'POST':
        tarea.delete()
        return redirect('lista_tareas')
    return render(request, 'tasks/task_confirm_delete.html', {'tarea': tarea})
