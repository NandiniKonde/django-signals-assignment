from django.db import models


from django.db import models


class Order(models.Model):
    name = models.CharField(max_length=100)


class SignalLog(models.Model):
    message = models.CharField(max_length=255)