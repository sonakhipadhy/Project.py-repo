🚌 SmartBus — Online Bus Ticket Booking System

SmartBus is a web-based bus ticket booking and management system developed using Python and Django. It provides a simple and user-friendly platform for passengers to search for buses, select seats, book tickets, and manage their bookings.

The project also includes management functionality for handling bus-related information and ticket operations.

✨ Features

👤 Passenger Features

- 🔍 Search for available buses
- 🚌 View bus and journey details
- 💺 Select available seats
- 🎫 Book bus tickets
- 📄 Generate and view ticket details
- 📥 Download tickets as PDF
- ❓ FAQ and passenger support section
- 🏠 User-friendly passenger homepage

⚙️ Management Features

- Manage bus and ticket-related information
- Manage passenger booking data
- View and maintain application records through Django's management/admin functionality

🎨 User Interface
- Responsive and clean web interface
- Custom CSS styling
- Interactive JavaScript components
- Separate passenger-facing templates

🛠️ Technologies Used
Technology| Purpose
Python| Backend programming
Django| Web framework
HTML5| Web page structure
CSS3| Styling and layout
JavaScript| Frontend interactions
SQLite3| Database
Django Templates| Dynamic web pages

📂 Project Structure

SmartBus/
├── smartbus_config/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── ...
├── tickets/
│   ├── migrations/
│   ├── management/
│   ├── templates/
│   │   └── passenger/
│   │       ├── home.html
│   │       ├── search_results.html
│   │       ├── seat_selection.html
│   │       ├── payment.html
│   │       ├── ticket_pdf.html
│   │       ├── faq_support.html
│   │       └── ...
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
├── static/
│   ├── css/
│   │   └── custom.css
│   └── js/
│       └── main.js
├── db.sqlite3
├── manage.py
└── README.md

🚀 Getting Started

1. Clone the Repository
git clone https://github.com/sonakhipadhy/Project.py-repo.git

2. Navigate to the Project Folder
cd Project.py-repo

3. Create a Virtual Environment
python -m venv venv

4. Activate the Virtual Environment
Windows:
venv\Scripts\activate
macOS/Linux:
source venv/bin/activate

5. Install Dependencies
If "requirements.txt" is available:
pip install -r requirements.txt
Otherwise:
pip install django

6. Apply Database Migrations
python manage.py migrate

7. Start the Development Server
python manage.py runserver

8. Open the Website
Open:
http://127.0.0.1:8000/

💡 How SmartBus Works

Passenger
    ↓
Home Page
    ↓
Search for Bus
    ↓
View Search Results
    ↓
Select Seat
    ↓
Enter Booking Details
    ↓
Payment
    ↓
Ticket Generated
    ↓
Download / View Ticket

📸 Screenshots

Add screenshots of your application here:

![SmartBus Home Page](screenshots/home.png)
![Bus Search](screenshots/search.png)
![Seat Selection](screenshots/seat-selection.png)
![Ticket](screenshots/ticket.png)

🎯 Project Objectives
- Provide an easy-to-use online bus booking platform.
- Simplify the process of searching for buses and selecting seats.
- Reduce the manual effort involved in ticket booking.
- Provide digital ticket generation.
- Gain practical experience with Django-based web development.
- Understand the integration of frontend and backend technologies.

🔮 Future Improvements
- 🔐 User authentication and registration
- 💳 Integration with a real online payment gateway
- 📧 Email confirmation for bookings
- 📱 Improved mobile responsiveness
- 🗺️ Live bus tracking
- 🔔 Booking notifications
- ⭐ Passenger reviews and ratings
- 📊 Advanced admin dashboard
- ☁️ Deployment to a cloud platform

🧠 What I Learned
Through this project, I gained practical experience in:
- Building web applications using Django
- Creating Django models, views, forms, and URLs
- Working with Django templates
- Connecting frontend pages with backend functionality
- Managing data using SQLite
- Creating reusable HTML templates
- Using CSS and JavaScript for frontend development
- Using Git and GitHub for version control

👩‍💻 Author

Sonakhi Padhi

Computer Science Undergraduate

Interested in Full-Stack Web Development, Python, Django, and AI/ML.

📌 Project Status

Status: Completed / Academic Project

⭐ If you find this project useful, feel free to star the repository!
