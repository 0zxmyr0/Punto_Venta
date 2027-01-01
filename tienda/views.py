from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ProductoForm
from .models import Producto, Venta


@login_required
def inicio(request):
    form = ProductoForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('inicio')
    productos = Producto.objects.select_related('marca').order_by('id')
    return render(request, 'tienda/inicio.html', {'form': form, 'productos': productos})


@login_required
@require_POST
def vender(request, producto_id):
    producto = get_object_or_404(Producto, pk=producto_id)
    Venta.objects.create(producto=producto, usuario=request.user, precio=producto.precio)
    return redirect('inicio')
