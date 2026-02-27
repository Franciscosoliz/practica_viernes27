from django.db import models

class tables(models.Model):
    name = models.CharField(max_length=120, unique=True)
    capacity = models.IntegerField(null=False)
    is_available = models.BooleanField(null=False,default=True)
    created_at =  models.DateTimeField(auto_now_add=True, null=False)

class orders(models.Model):
    table_id = models.ForeignKey(tables, on_delete=models.CASCADE, related_name="orders")
    items_summary = models.TextField(null=False)
    total = models.IntegerField(null=False)
    status = models.CharField(max_length=20, null=False, default="PENDING")
    created_at = models.DateTimeField(auto_now_add=True, null=False)
