from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from django.contrib.auth.models import User
from .models import Order  # فرض مثال

class MyAdminSite(admin.AdminSite):
    site_header = "مدیریت اختصاصی من"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('dashboard/', self.admin_view(self.dashboard))
        ]
        return custom_urls + urls

from django.db.models import Count

def dashboard(self, request):
    total_users = User.objects.count()
    total_orders = Order.objects.count()

    # نمونه نمودار: تعداد سفارشات ماهانه
    orders_by_month = Order.objects.extra(select={'month': "EXTRACT(month FROM created_at)"}).values('month').annotate(count=Count('id')).order_by('month')
    chart_labels = [f"ماه {int(o['month'])}" for o in orders_by_month]
    chart_data = [o['count'] for o in orders_by_month]

    context = dict(
        self.each_context(request),
        total_users=total_users,
        total_orders=total_orders,
        chart_labels=chart_labels,
        chart_data=chart_data,
    )
    return render(request, "admin/dashboard.html", context)

# جایگزینی پنل اصلی با پنل سفارشی
admin_site = MyAdminSite(name='myadmin')
