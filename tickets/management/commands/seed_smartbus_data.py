from datetime import date, time, timedelta
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from tickets.models import UserProfile, Bus, Route, Schedule, Booking, Payment, Ticket, Review, FAQ

User = get_user_model()

class Command(BaseCommand):
    help = 'Seeds initial Indian test data for SmartBus Cloud application'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE('Starting SmartBus Cloud Indian database seeding...'))

        # 1. Create Superuser / Admin
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@smartbuscloud.in',
                'first_name': 'System',
                'last_name': 'Administrator',
                'role': 'ADMIN',
                'is_staff': True,
                'is_superuser': True,
                'phone': '+91 98765 43210',
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
        
        UserProfile.objects.get_or_create(
            user=admin_user, 
            defaults={'address': 'Bandra Kurla Complex', 'city': 'Mumbai', 'state': 'Maharashtra'}
        )
        self.stdout.write(self.style.SUCCESS('Created Admin user: admin / admin123'))

        # 2. Create Bus Operators (Indian Fleet Operators)
        op1, _ = User.objects.get_or_create(
            username='operator1',
            defaults={
                'email': 'contact@neetatravels.in',
                'first_name': 'Neeta Luxury Travels',
                'last_name': 'Fleet',
                'role': 'OPERATOR',
                'phone': '+91 98220 11223',
            }
        )
        op1.set_password('operator123')
        op1.save()
        UserProfile.objects.get_or_create(user=op1, defaults={'city': 'Mumbai', 'state': 'Maharashtra'})

        op2, _ = User.objects.get_or_create(
            username='operator2',
            defaults={
                'email': 'support@vrlexpress.in',
                'first_name': 'VRL Multi-Axle Travels',
                'last_name': 'Fleet',
                'role': 'OPERATOR',
                'phone': '+91 98450 33445',
            }
        )
        op2.set_password('operator123')
        op2.save()
        UserProfile.objects.get_or_create(user=op2, defaults={'city': 'Bengaluru', 'state': 'Karnataka'})

        # 3. Create Sample Passenger
        p1, _ = User.objects.get_or_create(
            username='passenger1',
            defaults={
                'email': 'rahul.sharma@example.com',
                'first_name': 'Rahul',
                'last_name': 'Sharma',
                'role': 'PASSENGER',
                'phone': '+91 98190 77889',
            }
        )
        p1.set_password('passenger123')
        p1.save()
        UserProfile.objects.get_or_create(user=p1, defaults={'city': 'Delhi', 'state': 'Delhi'})

        self.stdout.write(self.style.SUCCESS('Created Operators & Passenger users (password: operator123 / passenger123)'))

        # 4. Create Major Indian Routes (Bidirectional)
        routes_data = [
            {'source': 'Mumbai', 'destination': 'Goa', 'distance_km': 590.0, 'estimated_duration': '10 Hours 30 Mins'},
            {'source': 'Goa', 'destination': 'Mumbai', 'distance_km': 590.0, 'estimated_duration': '10 Hours 30 Mins'},
            {'source': 'Delhi', 'destination': 'Jaipur', 'distance_km': 280.0, 'estimated_duration': '5 Hours 15 Mins'},
            {'source': 'Jaipur', 'destination': 'Delhi', 'distance_km': 280.0, 'estimated_duration': '5 Hours 15 Mins'},
            {'source': 'Bengaluru', 'destination': 'Hyderabad', 'distance_km': 570.0, 'estimated_duration': '9 Hours 45 Mins'},
            {'source': 'Hyderabad', 'destination': 'Bengaluru', 'distance_km': 570.0, 'estimated_duration': '9 Hours 45 Mins'},
            {'source': 'Chennai', 'destination': 'Madurai', 'distance_km': 460.0, 'estimated_duration': '7 Hours 30 Mins'},
            {'source': 'Madurai', 'destination': 'Chennai', 'distance_km': 460.0, 'estimated_duration': '7 Hours 30 Mins'},
            {'source': 'Pune', 'destination': 'Ahmedabad', 'distance_km': 660.0, 'estimated_duration': '11 Hours'},
            {'source': 'Ahmedabad', 'destination': 'Pune', 'distance_km': 660.0, 'estimated_duration': '11 Hours'},
            {'source': 'Kolkata', 'destination': 'Siliguri', 'distance_km': 560.0, 'estimated_duration': '12 Hours'},
            {'source': 'Siliguri', 'destination': 'Kolkata', 'distance_km': 560.0, 'estimated_duration': '12 Hours'},
        ]
        routes = []
        for r_info in routes_data:
            route, _ = Route.objects.get_or_create(
                source=r_info['source'],
                destination=r_info['destination'],
                defaults=r_info
            )
            routes.append(route)
        self.stdout.write(self.style.SUCCESS(f'Created {len(routes)} Bidirectional Indian Routes.'))

        # 5. Create Premium Indian Buses
        buses_data = [
            {'bus_number': 'MH-04-JK-1008', 'bus_name': 'Neeta Volvo Multi-Axle B11R', 'bus_type': 'VOLVO_MULTI_AXLE', 'capacity': 40, 'operator': op1, 'amenities': 'Free High-Speed WiFi, Reclining Leather Seats, AC, Mineral Water, Personal Entertainment Screen'},
            {'bus_number': 'KA-01-F-4592', 'bus_name': 'VRL Eco Electric Express', 'bus_type': 'ELECTRIC_EXPRESS', 'capacity': 36, 'operator': op2, 'amenities': 'Ultra Quiet Electric Engine, Fast Charging USB-C Ports, WiFi, Clean Restroom'},
            {'bus_number': 'DL-01-AB-3390', 'bus_name': 'Rajdhani AC Sleeper (2+1)', 'bus_type': 'AC_SLEEPER', 'capacity': 30, 'operator': op1, 'amenities': 'Individual Sleeper Berths, Pillow & Fresh Blanket, Individual AC Vents, Reading Light'},
            {'bus_number': 'TN-07-BX-8821', 'bus_name': 'Southern Luxury Express', 'bus_type': 'AC_SEATER', 'capacity': 44, 'operator': op2, 'amenities': 'WiFi, Power Outlets, Complimentary Snack Box, Mineral Water'},
        ]
        buses = []
        for b_info in buses_data:
            bus, _ = Bus.objects.get_or_create(
                bus_number=b_info['bus_number'],
                defaults=b_info
            )
            buses.append(bus)
        self.stdout.write(self.style.SUCCESS(f'Created {len(buses)} Buses.'))

        # 6. Create Departure Schedules
        schedules = []
        today = date.today()
        times_list = [(time(7, 30), time(18, 0)), (time(14, 0), time(21, 30)), (time(21, 30), time(7, 0))]
        fares = [1250.00, 650.00, 1100.00, 850.00, 1400.00, 950.00]

        for day_offset in range(0, 14):
            t_date = today + timedelta(days=day_offset)
            for idx, route in enumerate(routes):
                bus = buses[idx % len(buses)]
                d_time, a_time = times_list[idx % len(times_list)]
                schedule, _ = Schedule.objects.get_or_create(
                    bus=bus,
                    route=route,
                    travel_date=t_date,
                    departure_time=d_time,
                    defaults={
                        'arrival_time': a_time,
                        'fare': fares[idx % len(fares)],
                        'status': 'SCHEDULED',
                    }
                )
                schedules.append(schedule)

        self.stdout.write(self.style.SUCCESS(f'Created {len(schedules)} Schedules.'))

        # 7. Create Sample Indian Booking & Payment
        if schedules:
            sch = schedules[0]
            b1, created_b1 = Booking.objects.get_or_create(
                booking_id='SBC-IND99',
                defaults={
                    'passenger': p1,
                    'schedule': sch,
                    'seat_numbers': 'A1, A2',
                    'total_fare': sch.fare * 2,
                    'status': 'CONFIRMED',
                }
            )
            if created_b1:
                pay = Payment.objects.create(
                    booking=b1,
                    passenger=p1,
                    amount=b1.total_fare,
                    payment_method='UPI',
                    transaction_id='TXN-UPI99882211',
                    status='SUCCESS'
                )
                Ticket.objects.create(booking=b1)
                self.stdout.write(self.style.SUCCESS('Created Demo Booking SBC-IND99 with E-Ticket & UPI Payment.'))

        # 8. Create Sample FAQs
        faqs_data = [
            {'question': 'How do I download my digital bus ticket?', 'answer': 'Once your booking and payment are confirmed, your digital ticket with QR code is generated instantly. You can download or print the PDF directly from your Passenger Dashboard or booking confirmation page.', 'category': 'BOOKING'},
            {'question': 'What is the ticket cancellation policy?', 'answer': 'Cancellations made 24+ hours before departure receive a 90% refund. Cancellations made 12-24 hours prior receive 75% refund, and cancellations under 12 hours receive a 50% refund.', 'category': 'CANCELLATION'},
            {'question': 'Which payment methods are supported on SmartBus Cloud?', 'answer': 'We support instant UPI / QR code payments (Google Pay, PhonePe, Paytm, BHIM), Credit/Debit cards, Net Banking, and Digital Wallets.', 'category': 'PAYMENT'},
            {'question': 'Do I need to print my ticket or can I show it on mobile?', 'answer': 'You can show the digital e-ticket with the embedded QR code on your smartphone at the boarding gate.', 'category': 'GENERAL'},
        ]
        for f in faqs_data:
            FAQ.objects.get_or_create(question=f['question'], defaults=f)

        self.stdout.write(self.style.SUCCESS('SmartBus Cloud Indian data seeding completed successfully!'))
