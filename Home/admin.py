from django.contrib import admin

admin.site.site_header = "پنل مدیریت پروژه من"
admin.site.site_title = "مدیریت سایت"
admin.site.index_title = "به داشبورد خوش آمدید"
from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'product_name', 'user', 'amount', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('product_name', 'user__username')
