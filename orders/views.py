from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.admin.views.decorators import staff_member_required
from .models import Order, Product

@staff_member_required
def order_list(request):
    orders = Order.objects.exclude(status='completed').order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})

@staff_member_required
def update_status(request, order_id, status):
    order = get_object_or_404(Order, id=order_id)
    if status in dict(Order.STATUS_CHOICES):
        order.status = status
        order.save()
    return redirect('order_list')