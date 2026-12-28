from django.contrib import admin
from .models import AppointmentRequest, Message, Service

admin.site.register(Message)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active", "sort_order")
    list_editable = ("is_active", "sort_order")
    list_filter = ("is_active",)
    search_fields = ("name", "description")
    ordering = ("sort_order", "name")


@admin.register(AppointmentRequest)
class AppointmentRequestAdmin(admin.ModelAdmin):
    list_display = ("name", "service_category", "preferred_date", "preferred_time", "status", "created_at")
    list_filter = ("status", "service_category", "preferred_date")
    search_fields = ("name", "phone", "email", "requested_service")
    readonly_fields = ("request_id", "created_at")
