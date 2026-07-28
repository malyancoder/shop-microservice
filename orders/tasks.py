import time
from celery import shared_task
from .models import Order

@shared_task
def process_payment_and_notify(order_id):
    print(f"[Celery] Starting processing for Order ID: {order_id}")
    
    # شبیه‌سازی معطل شدن سیستم برای ارتباط با بانک (۵ ثانیه)
    time.sleep(5)
    
    try:
        order = Order.objects.get(id=order_id)
        order.status = 'paid'
        order.save()
        print(f"[Celery] Order {order_id} marked as PAID.")
        
        # شبیه‌سازی ارسال ایمیل
        time.sleep(2)
        print(f"[Celery] Notification sent to {order.customer_email}")
        return f"Order {order_id} processed successfully."
        
    except Order.DoesNotExist:
        print(f"[Celery] Order {order_id} not found!")
        return "Failed"
