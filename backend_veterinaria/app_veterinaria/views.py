from django.shortcuts import render, redirect, get_object_or_404
from .models import Propietario

def inicio(request):
    """
    Muestra la página de inicio.
    """
    return render(request, 'app_veterinaria/inicio.html')

# Vista para listar todos los propietarios y para buscar por nombre
def listar_propietarios(request):
    """
    Lista todos los propietarios. Si se proporciona un parámetro de búsqueda 'nombre',
    filtra los propietarios cuyo nombre lo contenga.
    """
    nombre_busqueda = request.GET.get('nombre', '')
    if nombre_busqueda:
        propietarios = Propietario.objects.filter(nombre__icontains=nombre_busqueda)
    else:
        propietarios = Propietario.objects.all()
    
    return render(request, 'app_veterinaria/listar_propietarios.html', {'propietarios': propietarios})

# Vista para crear un nuevo propietario
def crear_propietario(request):
    """
    Crea un nuevo propietario. Muestra un formulario vacío en una solicitud GET.
    Procesa los datos del formulario en una solicitud POST.
    """
    if request.method == 'POST':
        nombre = request.POST['nombre']
        direccion = request.POST['direccion']
        telefono = request.POST['telefono']
        email = request.POST['email']
        Propietario.objects.create(
            nombre=nombre,
            direccion=direccion,
            telefono=telefono,
            email=email
        )
        return redirect('listar_propietarios') # Redirige a la lista de propietarios
    
    return render(request, 'app_veterinaria/crear_propietario.html')

# Vista para actualizar un propietario existente
def actualizar_propietario(request, propietario_id):
    """
    Actualiza un propietario existente. Muestra el formulario con los datos
    actuales en una solicitud GET y procesa la actualización en una solicitud POST.
    """
    propietario = get_object_or_404(Propietario, pk=propietario_id)
    
    if request.method == 'POST':
        propietario.nombre = request.POST['nombre']
        propietario.direccion = request.POST['direccion']
        propietario.telefono = request.POST['telefono']
        propietario.email = request.POST['email']
        propietario.save()
        return redirect('listar_propietarios')
        
    return render(request, 'app_veterinaria/actualizar_propietario.html', {'propietario': propietario})

# Vista para borrar un propietario
def borrar_propietario(request, propietario_id):
    """
    Borra un propietario. Se recomienda que esta vista se llame desde una
    solicitud POST para seguridad.
    """
    propietario = get_object_or_404(Propietario, pk=propietario_id)
    if request.method == 'POST':
        propietario.delete()
        return redirect('listar_propietarios')
    
    # Es buena práctica tener una página de confirmación
    return render(request, 'app_veterinaria/confirmar_borrado.html', {'propietario': propietario})