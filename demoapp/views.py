from django.shortcuts import render

import threading
import time

from django.db import transaction
from django.http import HttpResponse

from .models import Order, SignalLog


def test_synchronous(request):

    start = time.time()

    print("Before save")

    Order.objects.create(name="Sync Test")

    print("After save")

    end = time.time()

    return HttpResponse(
        f"Execution Time = {end - start:.2f} seconds"
    )


def test_thread(request):

    caller_thread = threading.get_ident()

    print("Caller Thread ID:", caller_thread)

    Order.objects.create(name="Thread Test")

    return HttpResponse(
        f"Caller Thread = {caller_thread}"
    )


def test_transaction(request):

    SignalLog.objects.all().delete()

    try:
        with transaction.atomic():

            order = Order.objects.create(
                name="Transaction Test"
            )

            raise Exception("Force rollback")

    except Exception:
        pass

    order_count = Order.objects.count()
    signal_count = SignalLog.objects.count()

    return HttpResponse(
        f"Orders={order_count}, SignalLogs={signal_count}"
    )