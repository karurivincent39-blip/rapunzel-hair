from django.contrib import admin
from .models import AppointmentRequest, Message

admin.site.register(Message)


@admin.register(AppointmentRequest)
class AppointmentRequestAdmin(admin.ModelAdmin):
    list_display = ("name", "service_category", "preferred_date", "preferred_time", "status", "created_at")
    list_filter = ("status", "service_category", "preferred_date")
    search_fields = ("name", "phone", "email", "requested_service")
    readonly_fields = ("request_id", "created_at")
