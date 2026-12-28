from django.db import models
import uuid
from django.templatetags.static import static


class Message(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.created:%d %b %Y}"


class Service(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    image = models.CharField(
        max_length=500,
        blank=True,
        help_text="Image URL or static path such as images/hair-dressing.jpg",
    )
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ("sort_order", "name")

    def __str__(self):
        return self.name

    @property
    def image_src(self):
        if self.image.startswith(("https://", "http://", "/")):
            return self.image
        return static(self.image) if self.image else ""

    @property
    def desc(self):
        return self.description


class AppointmentRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending confirmation"
        CONFIRMED = "confirmed", "Confirmed"
        DECLINED = "declined", "Declined"

    request_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=30)
    email = models.EmailField(blank=True)
    service_category = models.CharField(max_length=100)
    requested_service = models.CharField(max_length=160, blank=True)
    preferred_date = models.DateField()
    preferred_time = models.TimeField()
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.service_category} ({self.preferred_date})"
