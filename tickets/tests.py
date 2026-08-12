from datetime import date, time
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from tickets.models import Bus, Route, Schedule, Booking, Payment, Ticket, FAQ

User = get_user_model()

class SmartBusCloudTestCase(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(username='admin_test', email='admin@test.com', password='pass', role='ADMIN')
        self.operator = User.objects.create_user(username='operator_test', email='op@test.com', password='pass', role='OPERATOR')
        self.passenger = User.objects.create_user(username='passenger_test', email='pa@test.com', password='pass', role='PASSENGER')

        self.route = Route.objects.create(
            source='New York',
            destination='Boston',
            distance_km=350.0,
            estimated_duration='4 Hours'
        )

        self.bus = Bus.objects.create(
            bus_number='SBC-TEST1',
            bus_name='Express Volvo',
            bus_type='VOLVO_MULTI_AXLE',
            capacity=40,
            operator=self.operator,
            is_approved=True
        )

        self.schedule = Schedule.objects.create(
            bus=self.bus,
            route=self.route,
            travel_date=date.today(),
            departure_time=time(10, 0),
            arrival_time=time(14, 0),
            fare=50.00,
            status='SCHEDULED'
        )

    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'SmartBus Cloud')

    def test_search_buses(self):
        response = self.client.get(reverse('search_buses'), {'source': 'New York', 'destination': 'Boston'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Express Volvo')

    def test_seat_selection_page(self):
        response = self.client.get(reverse('seat_selection', kwargs={'schedule_id': self.schedule.id}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Express Volvo')

    def test_booking_and_payment_flow(self):
        self.client.login(username='passenger_test', password='pass')
        
        # Step 1: Process booking
        response = self.client.post(
            reverse('process_booking', kwargs={'schedule_id': self.schedule.id}),
            {'selected_seats': 'A1, A2'}
        )
        self.assertEqual(response.status_code, 302)
        
        # Step 2: Payment gateway
        response_pay = self.client.post(reverse('payment_gateway'), {'payment_method': 'UPI'})
        self.assertEqual(response_pay.status_code, 302)

        # Verify booking in database
        booking = Booking.objects.get(passenger=self.passenger, schedule=self.schedule)
        self.assertEqual(booking.seat_numbers, 'A1, A2')
        self.assertEqual(booking.total_fare, 100.00)
        self.assertEqual(booking.status, 'CONFIRMED')
        
        # Verify ticket and payment created
        self.assertTrue(hasattr(booking, 'ticket'))
        self.assertTrue(hasattr(booking, 'payment'))
        self.assertEqual(booking.payment.status, 'SUCCESS')

    def test_analytics_api(self):
        self.client.login(username='admin_test', password='pass')
        response = self.client.get(reverse('analytics_api'))
        self.assertEqual(response.status_code, 200)
        json_data = response.json()
        self.assertIn('daily_bookings', json_data)
        self.assertIn('monthly_revenue', json_data)
        self.assertIn('occupancy', json_data)
