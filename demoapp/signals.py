import threading
import time

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Order, SignalLog


@receiver(post_save, sender=Order)
def order_saved_signal(sender, instance, created, **kwargs):

    print("=" * 50)
    print("SIGNAL START")

    print("Signal Thread ID:", threading.get_ident())

    # Deliberate delay to prove synchronous execution
    time.sleep(5)

    SignalLog.objects.create(
        message=f"Signal executed for Order {instance.id}"
    )

    print("SIGNAL END")
    print("=" * 50)