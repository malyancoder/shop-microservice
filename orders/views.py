from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Order
from .tasks import process_payment_and_notify

@csrf_exempt
def create_order_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            # ثبت سفارش در دیتابیس با وضعیت اولیه pending
            order = Order.objects.create(
                customer_email=data.get('customer_email'),
                product_name=data.get('product_name'),
                quantity=data.get('quantity', 1),
                total_price=data.get('total_price')
            )

            # ارسال تسک به سلری جهت اجرا در پس‌زمینه
            process_payment_and_notify.delay(order.id)

            return JsonResponse({
                'message': 'Order submitted! Payment is processing in background.',
                'order_id': order.id,
                'status': order.status
            }, status=201)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
            
    return JsonResponse({'message': 'Only POST requests allowed.'}, status=405)


def check_status_view(request, order_id):
    try:
        order = Order.objects.get(id=order_id)
        return JsonResponse({
            'order_id': order.id,
            'product': order.product_name,
            'status': order.status
        })
    except Order.DoesNotExist:
        return JsonResponse({'error': 'Order not found'}, status=404)

