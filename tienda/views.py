from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import ProductoForm
from .models import Producto


@login_required
def inicio(request):
    form = ProductoForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('inicio')
    productos = Producto.objects.select_related('marca').order_by('id')
    return render(request, 'tienda/inicio.html', {'form': form, 'productos': productos})
