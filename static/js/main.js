/* SmartBus Cloud - Main JavaScript */

document.addEventListener('DOMContentLoaded', function () {
    // 1. Dark Mode Switcher Setup
    const themeToggleBtn = document.getElementById('theme-toggle-btn');
    const currentTheme = localStorage.getItem('smartbus_theme') || 'light';
    document.documentElement.setAttribute('data-theme', currentTheme);
    updateThemeIcon(currentTheme);

    if (themeToggleBtn) {
        themeToggleBtn.addEventListener('click', function () {
            const activeTheme = document.documentElement.getAttribute('data-theme');
            const newTheme = activeTheme === 'dark' ? 'light' : 'dark';
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('smartbus_theme', newTheme);
            updateThemeIcon(newTheme);
        });
    }

    function updateThemeIcon(theme) {
        if (!themeToggleBtn) return;
        const icon = themeToggleBtn.querySelector('i');
        if (icon) {
            if (theme === 'dark') {
                icon.className = 'fas fa-sun text-warning';
            } else {
                icon.className = 'fas fa-moon text-dark';
            }
        }
    }

    // 2. Visual Seat Selection Logic
    const seatGrid = document.getElementById('seat-grid');
    if (seatGrid) {
        const farePerSeat = parseFloat(seatGrid.dataset.fare || 0);
        const selectedSeatsInput = document.getElementById('selected-seats-input');
        const selectedCountSpan = document.getElementById('selected-count');
        const selectedNamesSpan = document.getElementById('selected-names');
        const totalFareSpan = document.getElementById('total-fare-display');
        const proceedBookingBtn = document.getElementById('proceed-booking-btn');

        let selectedSeats = [];

        seatGrid.addEventListener('click', function (e) {
            const btn = e.target.closest('.seat-btn');
            if (!btn || btn.classList.contains('occupied')) return;

            const seatCode = btn.dataset.seat;
            if (btn.classList.contains('selected')) {
                btn.classList.remove('selected');
                selectedSeats = selectedSeats.filter(s => s !== seatCode);
            } else {
                btn.classList.add('selected');
                selectedSeats.push(seatCode);
            }

            // Update UI
            if (selectedSeatsInput) selectedSeatsInput.value = selectedSeats.join(',');
            if (selectedCountSpan) selectedCountSpan.textContent = selectedSeats.length;
            if (selectedNamesSpan) selectedNamesSpan.textContent = selectedSeats.length > 0 ? selectedSeats.join(', ') : 'None';
            if (totalFareSpan) totalFareSpan.textContent = (selectedSeats.length * farePerSeat).toFixed(2);
            
            if (proceedBookingBtn) {
                proceedBookingBtn.disabled = selectedSeats.length === 0;
            }
        });
    }

    // 3. Admin & Operator Analytics Charts (Chart.js)
    const analyticsChartCanvas = document.getElementById('chart-daily-bookings');
    if (analyticsChartCanvas) {
        fetch('/api/analytics/')
            .then(res => res.json())
            .then(data => {
                if (data.error) return;

                // Chart 1: Daily Bookings Line Chart
                new Chart(document.getElementById('chart-daily-bookings'), {
                    type: 'line',
                    data: {
                        labels: data.daily_bookings.labels,
                        datasets: [{
                            label: 'Bookings',
                            data: data.daily_bookings.data,
                            borderColor: '#4f46e5',
                            backgroundColor: 'rgba(79, 70, 229, 0.1)',
                            fill: true,
                            tension: 0.4
                        }]
                    },
                    options: { responsive: true, maintainAspectRatio: false }
                });

                // Chart 2: Monthly Revenue Bar Chart (₹)
                new Chart(document.getElementById('chart-monthly-revenue'), {
                    type: 'bar',
                    data: {
                        labels: data.monthly_revenue.labels,
                        datasets: [{
                            label: 'Revenue (₹)',
                            data: data.monthly_revenue.data,
                            backgroundColor: '#06b6d4'
                        }]
                    },
                    options: { responsive: true, maintainAspectRatio: false }
                });

                // Chart 3: Bus Occupancy % Bar Chart
                new Chart(document.getElementById('chart-occupancy'), {
                    type: 'bar',
                    data: {
                        labels: data.occupancy.labels,
                        datasets: [{
                            label: 'Occupancy Rate (%)',
                            data: data.occupancy.data,
                            backgroundColor: '#10b981'
                        }]
                    },
                    options: { responsive: true, maintainAspectRatio: false }
                });

                // Chart 4: Popular Routes Pie Chart
                new Chart(document.getElementById('chart-popular-routes'), {
                    type: 'doughnut',
                    data: {
                        labels: data.popular_routes.labels,
                        datasets: [{
                            data: data.popular_routes.data,
                            backgroundColor: ['#6366f1', '#06b6d4', '#10b981', '#f59e0b', '#ec4899']
                        }]
                    },
                    options: { responsive: true, maintainAspectRatio: false }
                });

                // Chart 5: Payment Success vs Failed vs Refunded
                new Chart(document.getElementById('chart-payment-stats'), {
                    type: 'pie',
                    data: {
                        labels: data.payment_stats.labels,
                        datasets: [{
                            data: data.payment_stats.data,
                            backgroundColor: ['#10b981', '#ef4444', '#f59e0b']
                        }]
                    },
                    options: { responsive: true, maintainAspectRatio: false }
                });

                // Chart 6: Cancellation Trends
                new Chart(document.getElementById('chart-cancellation-trends'), {
                    type: 'line',
                    data: {
                        labels: data.cancellation_trends.labels,
                        datasets: [{
                            label: 'Cancellation Rate (%)',
                            data: data.cancellation_trends.data,
                            borderColor: '#ef4444',
                            tension: 0.3
                        }]
                    },
                    options: { responsive: true, maintainAspectRatio: false }
                });
            })
            .catch(err => console.log('Analytics load info:', err));
    }
});
