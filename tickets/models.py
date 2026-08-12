import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('PASSENGER', 'Passenger'),
        ('OPERATOR', 'Bus Operator'),
        ('ADMIN', 'Administrator'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='PASSENGER')
    phone = models.CharField(max_length=15, blank=True, null=True)
    profile_picture = models.CharField(max_length=255, blank=True, null=True, help_text="URL or path to profile avatar")

    def is_passenger_user(self):
        return self.role == 'PASSENGER'

    def is_operator_user(self):
        return self.role == 'OPERATOR'

    def is_admin_user(self):
        return self.role == 'ADMIN' or self.is_superuser


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    address = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    emergency_contact = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f"Profile for {self.user.username}"


class Bus(models.Model):
    BUS_TYPE_CHOICES = (
        ('AC_SLEEPER', 'AC Sleeper (2+1)'),
        ('NON_AC_SLEEPER', 'Non-AC Sleeper (2+1)'),
        ('AC_SEATER', 'AC Seater (2+2)'),
        ('NON_AC_SEATER', 'Non-AC Seater (2+2)'),
        ('VOLVO_MULTI_AXLE', 'Volvo Multi-Axle Luxury'),
        ('ELECTRIC_EXPRESS', 'Electric Eco Express'),
    )
    bus_number = models.CharField(max_length=50, unique=True)
    bus_name = models.CharField(max_length=100)
    bus_type = models.CharField(max_length=30, choices=BUS_TYPE_CHOICES, default='AC_SEATER')
    capacity = models.IntegerField(default=40)
    amenities = models.TextField(help_text="Comma-separated amenities e.g. WiFi, Charging, Water, Blanket, TV", blank=True, default="WiFi, Charging Port, Water Bottle")
    operator = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'OPERATOR'}, related_name='operated_buses')
    is_approved = models.BooleanField(default=True, help_text="Admin approval status")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def get_amenities_list(self):
        if not self.amenities:
            return []
        return [item.strip() for item in self.amenities.split(',') if item.strip()]

    def average_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return round(sum(r.rating for r in reviews) / reviews.count(), 1)
        return 4.5  # default baseline demo rating

    def __str__(self):
        return f"{self.bus_name} ({self.bus_number}) - {self.get_bus_type_display()}"


class Route(models.Model):
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    distance_km = models.DecimalField(max_digits=6, decimal_places=2, help_text="Distance in kilometers")
    estimated_duration = models.CharField(max_length=50, help_text="e.g. 6 Hours 30 Mins")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('source', 'destination')

    def __str__(self):
        return f"{self.source} to {self.destination} ({self.distance_km} km)"


class Schedule(models.Model):
    STATUS_CHOICES = (
        ('SCHEDULED', 'Scheduled'),
        ('DEPARTED', 'Departed'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    )
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='schedules')
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='schedules')
    travel_date = models.DateField()
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    fare = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SCHEDULED')

    def available_seats_count(self):
        total = self.bus.capacity
        booked = Booking.objects.filter(schedule=self, status='CONFIRMED').values_list('seat_numbers', flat=True)
        booked_count = 0
        for seat_str in booked:
            if seat_str:
                booked_count += len([s for s in seat_str.split(',') if s.strip()])
        return max(0, total - booked_count)

    def occupancy_percentage(self):
        if self.bus.capacity <= 0:
            return 0
        avail = self.available_seats_count()
        booked = self.bus.capacity - avail
        return round((booked / self.bus.capacity) * 100, 1)

    def __str__(self):
        return f"{self.bus.bus_name} | {self.route.source} -> {self.route.destination} | {self.travel_date} ({self.departure_time})"


class Booking(models.Model):
    STATUS_CHOICES = (
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
    )
    booking_id = models.CharField(max_length=20, unique=True, editable=False)
    passenger = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    schedule = models.ForeignKey(Schedule, on_delete=models.CASCADE, related_name='bookings')
    seat_numbers = models.CharField(max_length=100, help_text="Comma-separated seat numbers e.g. A1, A2")
    total_fare = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='CONFIRMED')
    booked_at = models.DateTimeField(auto_now_add=True)
    cancellation_date = models.DateTimeField(blank=True, null=True)
    refund_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def save(self, *args, **kwargs):
        if not self.booking_id:
            self.booking_id = f"SBC-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    def get_seats_list(self):
        return [s.strip() for s in self.seat_numbers.split(',') if s.strip()]

    def seat_count(self):
        return len(self.get_seats_list())

    def __str__(self):
        return f"Booking {self.booking_id} - {self.passenger.username} ({self.seat_numbers})"


class Payment(models.Model):
    METHOD_CHOICES = (
        ('CARD', 'Credit / Debit Card'),
        ('UPI', 'UPI / QR Payment'),
        ('NETBANKING', 'Net Banking'),
        ('WALLET', 'Digital Wallet'),
    )
    STATUS_CHOICES = (
        ('SUCCESS', 'Successful'),
        ('FAILED', 'Failed'),
        ('REFUNDED', 'Refunded'),
    )
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='payment')
    passenger = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=METHOD_CHOICES, default='UPI')
    transaction_id = models.CharField(max_length=50, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SUCCESS')
    paid_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"TXN {self.transaction_id} - ${self.amount} ({self.status})"


class Ticket(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='ticket')
    ticket_number = models.CharField(max_length=50, unique=True)
    qr_code_data = models.TextField()
    generated_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.ticket_number:
            self.ticket_number = f"TKT-{uuid.uuid4().hex[:10].upper()}"
        if not self.qr_code_data:
            self.qr_code_data = f"SMARTBUS|{self.ticket_number}|{self.booking.booking_id}|{self.booking.passenger.username}|{self.booking.seat_numbers}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Ticket {self.ticket_number} for {self.booking.booking_id}"


class Review(models.Model):
    passenger = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(default=5)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.passenger.username} for {self.bus.bus_name} ({self.rating} Stars)"


class FAQ(models.Model):
    CATEGORY_CHOICES = (
        ('BOOKING', 'Ticket Booking'),
        ('PAYMENT', 'Payment & Refunds'),
        ('CANCELLATION', 'Cancellation Policy'),
        ('GENERAL', 'General & Support'),
    )
    question = models.CharField(max_length=255)
    answer = models.TextField()
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='GENERAL')

    def __str__(self):
        return self.question
